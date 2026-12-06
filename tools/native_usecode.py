"""Native Usecode reader/relocator for authorized local conversion.

No original instruction streams belong in reports or source control. Replacements
are keyed by original instruction offsets; all other instructions, data, externs,
event/caller context and original jump destinations remain native.
"""
from dataclasses import dataclass
import re
import struct

SHORT_JUMPS={'op_relative_jump','op_unconditional_jump','op_argnum_reljump','op_immed_and_relative_jump','op_sloop'}
LONG_JUMPS={'op_relative_jump32','op_uncond_jump32','op_argnum_reljump32','op_immedreljump32','op_sloop32'}


def descriptors(engine):
    text=(engine/'tools/uctools.h').read_text(encoding='utf-8')
    pattern=r'opcode_desc\{\s*(nullptr|"[^"]*")\s*,\s*(\d+),\s*(\w+),\s*\d+,\s*\d+\s*\}\s*,?\s*//\s*([0-9a-fA-F]{2})\b'
    result={int(op,16):(None if name=='nullptr' else name[1:-1],int(size),kind)
            for name,size,kind,op in re.findall(pattern,text)}
    if not result or not any(d[2] in SHORT_JUMPS for d in result.values()):
        raise ValueError('Native opcode descriptors unavailable')
    return result


def intrinsic_table(engine):
    text=(engine/'usecode/siintrinsics.h').read_text(encoding='utf-8')
    return {int(index,16):name for name,index in re.findall(r'USECODE_INTRINSIC_PTR\(\s*(\w+)\s*\),?\s*//\s*0x([0-9a-fA-F]+)',text)}


def intrinsic_ids(engine):
    return {name:index for index,name in intrinsic_table(engine).items()}


def instructions(code,desc):
    result=[];pos=0
    while pos<len(code):
        op=code[pos]
        if op not in desc or desc[op][0] is None:raise ValueError(f'Unsupported native opcode{op:02X}')
        size=desc[op][1]
        if pos+1+size>len(code):raise ValueError('Truncated native instruction')
        result.append((pos,op,code[pos+1:pos+1+size]));pos+=1+size
    return result


@dataclass
class Function:
    id:int
    data:bytes
    args:int
    locals:int
    externs:bytes
    code:bytes
    extended:bool=False

    def encode(self):
        extended=self.extended
        body=struct.pack('<I' if extended else '<H',len(self.data))+self.data
        body+=struct.pack('<HHH',self.args,self.locals,len(self.externs)//2)+self.externs+self.code
        if len(body)>65535 and not extended:
            return Function(self.id,self.data,self.args,self.locals,self.externs,self.code,True).encode()
        if extended:return struct.pack('<HHI',0xffff,self.id,len(body))+body
        return struct.pack('<HH',self.id,len(body))+body

    def rewrite(self,desc,replacements,extra_locals=0,entry_prefix=b''):
        ops=instructions(self.code,desc);boundaries={off for off,_,_ in ops}|{len(self.code)}
        if set(replacements)-boundaries or len(self.code) in replacements:
            raise ValueError('Replacement is not an original instruction')
        branches={};wide=set()
        for off,op,data in ops:
            kind=desc[op][2]
            if kind not in SHORT_JUMPS|LONG_JUMPS:continue
            width=2 if kind in SHORT_JUMPS else 4
            target=off+1+len(data)+int.from_bytes(data[-width:],'little',signed=True)
            if target not in boundaries:raise ValueError(f'Original branch escapes instruction boundary{self.id:X}:{off:X}')
            if off in replacements:raise ValueError('Branch replacement needs a separate reviewed transformation')
            branches[off]=(target,width)
        while True:
            mapping={};pos=len(entry_prefix)
            for off,op,data in ops:
                mapping[off]=pos;pos+=len(replacements[off]) if off in replacements else 1+len(data)+(2 if off in wide else 0)
            mapping[len(self.code)]=pos;changed=False
            for off,(target,width) in branches.items():
                size=1+desc[self.code[off]][1]+(2 if off in wide else 0)
                displacement=mapping[target]-mapping[off]-size
                if width==2 and off not in wide and not -32768<=displacement<=32767:
                    promoted=self.code[off]|0x80
                    if promoted not in desc or desc[promoted][2] not in LONG_JUMPS:raise ValueError('Native branch cannot be widened')
                    wide.add(off);changed=True
            if not changed:break
        result=bytearray(entry_prefix)
        for off,op,data in ops:
            if off in replacements:result.extend(replacements[off]);continue
            if off in branches:
                target,width=branches[off];prefix=data[:-width]
                if off in wide:op|=0x80;width=4
                displacement=mapping[target]-(len(result)+1+len(prefix)+width)
                data=prefix+displacement.to_bytes(width,'little',signed=True)
            result.extend(bytes([op])+data)
        output=Function(self.id,self.data,self.args,self.locals+extra_locals,self.externs,bytes(result),self.extended)
        # Independently decode emitted boundaries and verify every original edge.
        decoded={off:(op,data) for off,op,data in instructions(output.code,desc)}
        for off,(target,width) in branches.items():
            op,data=decoded[mapping[off]];width=4 if desc[op][2] in LONG_JUMPS else 2
            actual=mapping[off]+1+len(data)+int.from_bytes(data[-width:],'little',signed=True)
            if actual!=mapping[target]:raise ValueError('Relocated branch changed destination')
        for off,op,data in ops:
            if off in replacements or off in branches:continue
            if decoded[mapping[off]]!=(op,data):raise ValueError('Unselected instruction changed')
        return output,{'original_instructions':len(ops),'replaced_instructions':len(replacements),
                       'preserved_branch_edges':len(branches),'widened_branches':len(wide),
                       'data_externs_arguments_unchanged':True,'extra_locals':extra_locals,'entry_prefix_bytes':len(entry_prefix)}


def read_functions(payload):
    functions=[];pos=0;seen=set()
    while pos<len(payload):
        if pos+4>len(payload):raise ValueError('Truncated Usecode function header')
        fid,length=struct.unpack_from('<HH',payload,pos);extended=fid in (0xfffe,0xffff)
        if fid==0xfffe:raise ValueError('32-bit function IDs require an explicit new contract')
        if extended:
            if pos+8>len(payload):raise ValueError('Truncated extended function header')
            _,fid,length=struct.unpack_from('<HHI',payload,pos);start=pos+8;size=4
        else:start=pos+4;size=2
        end=start+length
        if end>len(payload) or start+size>end or fid in seen:raise ValueError('Invalid/duplicate Usecode function')
        seen.add(fid);data_length=int.from_bytes(payload[start:start+size],'little');header=start+size+data_length
        if header+6>end:raise ValueError('Truncated native function data')
        argc,locals_count,external_count=struct.unpack_from('<HHH',payload,header);code=header+6+external_count*2
        if code>end:raise ValueError('Truncated native external table')
        functions.append(Function(fid,payload[start+size:header],argc,locals_count,payload[header+6:code],payload[code:end],extended));pos=end
    return functions


def push(value):return b'\x1f'+struct.pack('<h',value)
def local(index):return b'\x21'+struct.pack('<H',index)
def pop(index):return b'\x12'+struct.pack('<H',index)
def intrinsic(index,count,returns=True):return bytes([0x38 if returns else 0x39])+struct.pack('<HB',index,count)
def array_set(index,element,value):return value+push(element)+b'\x46'+struct.pack('<H',index)


class Assembler:
    def __init__(self):self.code=bytearray();self.labels={};self.edges=[]
    def emit(self,data):self.code.extend(data)
    def label(self,name):
        if name in self.labels:raise ValueError('Duplicate generated label')
        self.labels[name]=len(self.code)
    def jump(self,opcode,label):
        self.code.append(opcode);self.edges.append((len(self.code),label));self.code.extend(bytes(2))
    def finish(self):
        for offset,label in self.edges:
            displacement=self.labels[label]-(offset+2)
            self.code[offset:offset+2]=struct.pack('<h',displacement)
        return bytes(self.code)

"""Reproduce the isolated native display_area alternative; not a candidate fix."""
import argparse
from pathlib import Path
import shutil
from native_usecode import Assembler, array_set, descriptors, instructions, intrinsic, intrinsic_ids, local, pop, push, read_functions

ROOT = Path(__file__).resolve().parents[1]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('patch', 'engine-source', 'output'):
        p.add_argument('--'+name, type=Path, required=True)
    a = p.parse_args()
    output = a.output.resolve()
    if output.exists() or not output.is_relative_to(ROOT.parents[1]/'test-output'):
        raise ValueError('Use a fresh private workspace test-output directory')
    ids, desc = intrinsic_ids(a.engine_source), descriptors(a.engine_source)
    functions = read_functions((a.patch/'usecode').read_bytes())
    out = []
    changed = 0
    for f in functions:
        if f.id == 0x9b6:
            slot = f.args+f.locals
            returns = [o for o, op, data in instructions(f.code, desc) if op==0x25]
            if len(returns)!=1:
                raise ValueError('Unexpected helper return structure')
            block = Assembler()
            block.emit(b'\x48'+push(2)+b'\x22')
            block.jump(0x05, 'done')
            block.emit(local(1)+intrinsic(ids['get_object_position'],1)+pop(slot))
            block.emit(array_set(slot,4,local(1)+intrinsic(ids['get_map_num'],1)))
            block.emit(local(slot)+intrinsic(ids['display_area'],1,False))
            block.label('done')
            block.emit(b'\x25')
            f, _ = f.rewrite(desc, {returns[0]:block.finish()}, extra_locals=1)
            changed += 1
        out.append(f.encode())
    if changed != 1:
        raise ValueError('Expected transformed9B6 helper once')
    shutil.copytree(a.patch, output/'patch')
    (output/'patch/usecode').write_bytes(b''.join(out))
    (output/'.incomplete').write_text('Native modal-viewer alternative only; not accepted gameplay\n')
    print(output/'patch')


if __name__=='__main__':
    main()

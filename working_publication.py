"""Publish the printable project, cumulative assembly guide and catalogue."""
from pathlib import Path
import os
import shutil

import working_3mf
import working_assembly


def main(**kwargs):
    selected = kwargs.get("filter", "")
    studio = os.environ.get("BAMBU_STUDIO_EXE") or shutil.which("bambu-studio") or "C:/Program Files/Bambu Studio/bambu-studio.exe"
    validate_slice = kwargs.get("slice_profiles", Path(studio).is_file())
    working_3mf.main(filter=selected, slice_profiles=validate_slice)
    working_assembly.main(filter=selected, blender=kwargs.get("blender"))
    import working_readmes
    working_readmes.main()


if __name__ == "__main__":
    main()


"""Refresh the published catalogue after building the guides."""
from working_readmes import main

if __name__ == "__main__":
    main()
    import working_showcase
    working_showcase.main()

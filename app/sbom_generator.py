from app.utils import get_installed_packages, save_json

def generate_sbom(output_file):
    packages = get_installed_packages()

    sbom = {
        "project": "College SBOM Generator",
        "version": "1.0",
        "components": packages
    }

    save_json(sbom, output_file)
    print("SBOM generated successfully.")

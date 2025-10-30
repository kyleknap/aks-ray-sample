import adlfs
import ray



# Initialize Ray
ray.init()

# Configuration - replace with your actual values
STORAGE_ACCOUNT_NAME = "kyleknapptest"
CONTAINER_NAME = "ray-playground"
INPUT_PATH = f"{CONTAINER_NAME}/input/"
OUTPUT_PATH = f"{CONTAINER_NAME}/output/"


fsspec_fs = adlfs.AzureBlobFileSystem(account_name=STORAGE_ACCOUNT_NAME, anon=False)


# Read data from ADLS using Ray Data
print("Reading data from Azure Blob Storage...")
ds = ray.data.read_csv(
    INPUT_PATH,
    filesystem=fsspec_fs
)

print(f"Dataset schema: {ds.schema()}")
print(f"Total rows: {ds.count()}")

# Write back to ADLS
print(f"\nWriting results to {OUTPUT_PATH}...")
ds.write_parquet(
    OUTPUT_PATH,
    filesystem=fsspec_fs
)

print("Processing complete!")


ray.shutdown()

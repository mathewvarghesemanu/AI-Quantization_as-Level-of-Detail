import os
import sys


def ensure_legacy_python():
    if sys.version_info[:2] != (3, 7):
        current = "{}.{}.{}".format(*sys.version_info[:3])
        raise RuntimeError(
            "This project expects Python 3.7.x because it uses TensorFlow 1.x "
            "and tensorflow.contrib. Current Python: {}.".format(current)
        )


def ensure_tensorflow_1x(tf_module):
    version = getattr(tf_module, "__version__", "unknown")
    if not version.startswith("1."):
        raise RuntimeError(
            "This project requires TensorFlow 1.x with tensorflow.contrib. "
            "Current TensorFlow: {}.".format(version)
        )


def ensure_h36m_dataset(dataset_name, project_root):
    if dataset_name != "human3.6m":
        return

    dataset_dir = os.path.join(project_root, "data", "h3.6m", "dataset")
    if os.path.isdir(dataset_dir):
        return

    zip_path = os.path.join(project_root, "data", "h3.6m.zip")
    hint = ""
    if os.path.isfile(zip_path):
        hint = " Found archive at {}. Extract it so the files end up under {}.".format(
            zip_path, dataset_dir
        )

    raise FileNotFoundError(
        "Human3.6M data directory not found: {}.{}".format(dataset_dir, hint)
    )

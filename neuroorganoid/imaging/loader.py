from pathlib import Path
import cv2
import numpy as np
SUPPORTED_FORMATS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".tif",
    ".tiff",
    ".bmp"
}

def load_image(image_path: str | Path) -> np.ndarray:
    """
    读取指定路径的图像文件。

    Parameters
    ----------
    image_path : str | Path
        图像文件的路径。

    Returns
    -------
    np.ndarray
        读取后的BGR彩色图像数组。
    """

    # 1. 将输入路径转换为Path对象
    image_path = Path(image_path)

    # 2. 检查文件是否存在
    if not image_path.is_file():
        raise FileNotFoundError(
            f"Image file not found: {image_path}"
        )

    # 3. 检查图像文件格式
    if image_path.suffix.lower() not in SUPPORTED_FORMATS:
        raise ValueError(
            f"Unsupported image format: {image_path.suffix}"
        )

    # 4. 读取图像的原始二进制数据
    image_data = np.fromfile(
        str(image_path),
        dtype=np.uint8
    )

    # 5. 检查文件是否为空
    if image_data.size == 0:
        raise ValueError(
            f"Image file is empty: {image_path}"
        )

    # 6. 将二进制数据解码为图像数组
    image = cv2.imdecode(
        image_data,
        cv2.IMREAD_COLOR
    )

    # 7. 检查图像是否成功解码
    if image is None:
        raise ValueError(
            f"Failed to decode image: {image_path}"
        )

    # 8. 返回图像数组
    return image


def get_image_info(image: np.ndarray) -> dict:
    """
    获取图像的基本属性。

    Parameters
    ----------
    image : np.ndarray
        输入图像数组。

    Returns
    -------
    dict
        包含图像基本属性的字典。
    """

    # 1. 获取图像高度和宽度
    height, width = image.shape[:2]

    # 2. 获取图像通道数
    if image.ndim == 2:
        channels = 1
    else:
        channels = image.shape[2]

    # 3. 将图像信息组织为字典
    image_info = {
        "height": height,
        "width": width,
        "channels": channels,
        "dtype": str(image.dtype),
        "shape": image.shape,
        "size_bytes": image.nbytes
    }

    # 4. 返回图像信息
    return image_info
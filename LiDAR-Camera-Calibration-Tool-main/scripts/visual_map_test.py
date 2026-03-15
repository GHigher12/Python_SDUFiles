import numpy as np
import open3d as o3d
import cv2
import colorsys
import matplotlib.pyplot as plt


def load_pcd(pcd_file_path):
    pcd = o3d.io.read_point_cloud(pcd_file_path)
    points = np.asarray(pcd.points)
    print(f"Loaded {points.shape[0]} points from the PCD file.")
    return points


def transform_point_cloud(points, rotation_matrix, translation_vector):
    """
    将激光雷达点云从雷达坐标系转换到相机坐标系
    """
    transformed_points = np.dot(points, rotation_matrix.T) + translation_vector
    return transformed_points


def filter_points_by_fov(points, horizontal_fov_deg, vertical_fov_deg):
    """
    过滤点云，使其位于水平和垂直视野范围内
    :param points: 输入点云 [N, 3] 维度
    :param horizontal_fov_deg: 水平视野 (degree)，例如 [-30, 30]
    :param vertical_fov_deg: 垂直视野 (degree)，例如 [-10, 10]
    :return: 筛选后的点云
    """

    valid_z_mask = points[:, 2] >= 0
    points = points[valid_z_mask]
    x = points[:, 0]
    y = points[:, 1]
    z = points[:, 2]
    # 计算水平角度（azimuth）和垂直角度（elevation）
    # azimuth = np.arctan2(y, x) * 180 / np.pi  # 转换为度数
    # elevation = np.arctan2(z, np.sqrt(x ** 2 + y ** 2)) * 180 / np.pi  # 转换为度数
    #
    # # 筛选在水平和垂直视野范围内的点
    # horizontal_mask = (azimuth >= horizontal_fov_deg[0]) & (azimuth <= horizontal_fov_deg[1])
    # vertical_mask = (elevation >= vertical_fov_deg[0]) & (elevation <= vertical_fov_deg[1])
    #
    # # 返回在视野范围内的点
    # mask = horizontal_mask & vertical_mask
    # filtered_points = points[mask]
    # 水平角度 (使用 arctan2 来保持正负号)
    horizontal_angles = np.degrees(np.arctan2(x, z))

    # 垂直角度
    vertical_angles = np.degrees(np.arctan2(y, z))

    # 筛选出在视野范围内的点
    horizontal_fov_min, horizontal_fov_max = -45, 45  # 水平视野 [-63, 63]
    vertical_fov_min, vertical_fov_max = -15, 95  # 垂直视野 [-55, 55]

    in_fov_mask = (horizontal_angles >= horizontal_fov_min) & (horizontal_angles <= horizontal_fov_max) & \
                  (vertical_angles >= vertical_fov_min) & (vertical_angles <= vertical_fov_max)

    # 过滤掉不在视野范围内的点
    filtered_points = points[in_fov_mask]
    return filtered_points


def project_points_to_image(points, camera_matrix, distortion_coeffs, image_shape):
    """
    将点云投影到图像平面
    :param points: 输入点云 [N, 3] 维度
    :param camera_matrix: 相机内参矩阵
    :param distortion_coeffs: 畸变系数
    :param image_shape: 图像尺寸 (height, width)
    :return: 投影到图像平面的像素点 [N, 2]
    """
    # 将点云坐标转换为相机坐标的齐次坐标
    points_2d, _ = cv2.projectPoints(points, np.zeros((3, 1)), np.zeros((3, 1)),
                                     camera_matrix, distortion_coeffs)

    # 去掉额外的维度，将结果转换为 [N, 2] 形式
    points_2d = np.squeeze(points_2d)

    # 获取图像的高度和宽度
    height, width = image_shape

    # 剔除超出图像边界的点，只保留在图像范围内的点
    in_image_mask = (points_2d[:, 0] >= 0) & (points_2d[:, 0] < width) & \
                    (points_2d[:, 1] >= 0) & (points_2d[:, 1] < height)

    # 仅保留在图像范围内的投影点
    points_2d_in_image = points_2d[in_image_mask]

    return points_2d_in_image


def depth_to_color(points):
    """
    根据深度信息生成颜色
    """
    x = points[:, 0]
    y = points[:, 0]
    z = points[:, 1]
    # 计算每个点到原点的距离，公式为 sqrt(x^2 + y^2 + z^2)
    depths= np.linalg.norm(points, axis=1)  # 计算每个点的欧氏距离


    min_depth = np.min(depths)
    max_depth = np.max(depths)

    norm_depths = (depths - min_depth) / (max_depth - min_depth)  # 归一化深度
    colors = np.zeros((len(depths), 3))

    for i, norm_depth in enumerate(norm_depths):
        h = (1.0 - norm_depth) * 240 / 360  # 从蓝色到红色的颜色映射 (HSV颜色空间)
        r, g, b = colorsys.hsv_to_rgb(h, 1.0, 1.0)
        colors[i] = [r, g, b]

    return (colors * 255).astype(np.uint8)


def visualize_point_cloud(points):
    """
    使用 open3d 可视化点云，并按距离复色。
    距离最近的为蓝色，距离最远的为红色，距离越远颜色越红。
    同时在原点处添加坐标轴。
    """
    # 创建点云对象
    pcd = o3d.geometry.PointCloud()
    pcd.points = o3d.utility.Vector3dVector(points)

    # 计算每个点到原点的距离，公式为 sqrt(x^2 + y^2 + z^2)
    distances = np.linalg.norm(points, axis=1)  # 计算每个点的欧氏距离

    # 获取最小和最大距离，用于归一化
    dist_min = distances.min()
    dist_max = distances.max()

    # 归一化距离到 [0, 1]，用于颜色映射
    dist_normalized = (distances - dist_min) / (dist_max - dist_min)

    # 生成颜色梯度，距离最小为蓝色 [0, 0, 1]，最大为红色 [1, 0, 0]
    colors = np.zeros((points.shape[0], 3))  # 创建一个 N x 3 的颜色数组
    colors[:, 0] = dist_normalized  # 红色分量与归一化距离一致
    colors[:, 2] = 1 - dist_normalized  # 蓝色分量与反向归一化距离一致

    # 将颜色赋给点云对象
    pcd.colors = o3d.utility.Vector3dVector(colors)

    # 创建坐标系对象，位于原点，轴长为1.0
    coordinate_frame = o3d.geometry.TriangleMesh.create_coordinate_frame(size=1.0, origin=[0, 0, 0])

    # 显示点云和坐标轴
    o3d.visualization.draw_geometries([pcd, coordinate_frame], window_name="Distance-Colored Point Cloud with Axes")


# 示例：生成随机点云并可视化
# points = np.random.rand(1000, 3)  # 生成 1000 个随机点 (x, y, z)
# visualize_point_cloud(points)

def visualize_projection(image, points_2d, colors):
    """
    在图像上可视化点云投影
    """
    for point, color in zip(points_2d, colors):
        color_tuple = tuple(map(int, color))  # 转换为整数
        cv2.circle(image, (int(point[0]), int(point[1])), 3, color_tuple, -1)

    cv2.imshow('Projected Points', image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def rotate_point_cloud_z(points, angle_deg):
    """
    绕 Z 轴旋转点云
    :param points: 输入点云 [N, 3]
    :param angle_deg: 旋转角度（度数）
    :return: 旋转后的点云
    """
    angle_rad = np.radians(angle_deg)
    rotation_matrix_z = np.array([
        [np.cos(angle_rad), -np.sin(angle_rad), 0],
        [np.sin(angle_rad), np.cos(angle_rad), 0],
        [0, 0, 1]
    ])
    rotated_points = np.dot(points, rotation_matrix_z.T)
    return rotated_points


# 文件路径
pcd_file_path = 'E:\\Python_Files\\LiDAR-Camera-Calibration-Tool-main\\data\\1.pcd'
image_file_path = 'E:\\Python_Files\\LiDAR-Camera-Calibration-Tool-main\\data\\1.jpg'

# 加载点云
points = load_pcd(pcd_file_path)

# 给定相机内参矩阵
camera_matrix = np.array([[431.21148007, 0, 342.61949669],
                          [0, 434.75159548, 248.78279395],
                          [0, 0, 1]], dtype=np.float32)

# 畸变系数
distortion_coeffs = np.array([-0.36081751, 0.1233966, -0.00261921, -0.00171884, 0.03768071])
# distortion_coeffs = np.array([0,0,0,0,0])
# 给定外参（旋转矩阵和平移向量）
rotation_matrix = np.array([[0.208456, -3.59251e-06, 0.978032],
                            [-0.978032 , -7.65703e-07, 0.208456],
                            [-1.13723e-19, -1, -3.67321e-06]])
translation_vector = np.array([-0.281348, -0.0799996, -0.188553])
# visualize_point_cloud(points)
'''

Final Transfromation Matrix:
    0.208456    -0.978032 -1.13723e-19    -0.281348
-3.59251e-06 -7.65703e-07           -1   -0.0799996
    0.978032     0.208456 -3.67321e-06    -0.188553
           0            0            0            1

'''

# 转换点云至相机坐标系
transformed_points = transform_point_cloud(points, rotation_matrix.T, translation_vector)
# visualize_point_cloud(transformed_points)
rotated_points = rotate_point_cloud_z(transformed_points, 0)
# visualize_point_cloud(rotated_points)
# 视角裁剪
horizontal_fov = [-63, 63]  # 水平视野范围 (degrees)
vertical_fov = [-53, 53]
# vertical_fov = [-53, 53]  # 垂直视野范围 (degrees)
filtered_points = filter_points_by_fov(rotated_points, horizontal_fov, vertical_fov)
# 可视化裁剪后的点云
# visualize_point_cloud(filtered_points)

# 加载图片
image = cv2.imread(image_file_path)

# 投影点云到图像
image_shape = image.shape[:2]
points_2d = project_points_to_image(filtered_points, camera_matrix, distortion_coeffs, image_shape)

# 颜色编码（根据深度）
depths = filtered_points[:, 2]
colors = depth_to_color(filtered_points)

# 在图像上可视化点云投影
visualize_projection(image, points_2d, colors)

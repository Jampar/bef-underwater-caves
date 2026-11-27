from pathlib import Path

from .dataclasses.depth_data     import DepthData
from .dataclasses.dvl_data       import DVLData
from .dataclasses.imu_data       import IMUData
from .dataclasses.imu_data_ros   import ROSIMUData
from .dataclasses.odometry_data  import OdometryData
from .dataclasses.sonar_data     import SonarData
from .dataclasses.transform_data import TransformData

class CavesDataset:


    def __init__(self,
                 directory : str | Path):

        directory = Path(directory)

        self.depth_data     = DepthData(directory / "depth_sensor.txt")
        self.dvl_data       = DVLData(directory / "dvl_linkquest.txt")
        self.imu_1_data     = IMUData(directory / "imu_adis.txt")
        self.imu_1_data_ros = ROSIMUData(directory / "imu_adis_ros.txt")
        self.imu_2_data     = IMUData(directory / "imu_xsens_mti.txt")
        self.imu_2_ros      = ROSIMUData(directory / "imu_xsens_mti_ros.txt")
        self.odometry_data  = OdometryData(directory / "odometry.txt")
        self.micron_data    = SonarData(directory / "sonar_micron_ros.txt")
        self.seaking_data   = SonarData(directory / "sonar_seaking_ros.txt")
        self.transform_data = TransformData(directory / "tf.txt")
from scipy.spatial.transform import Rotation

import numpy as np

from ..sensor_data import SensorData


class IMUData(SensorData):

    @property
    def euler(self) -> np.ndarray:
        return self.columns_of("field.roll",
                               "field.pitch",
                               "field.yaw")

    @property
    def orientation(self) -> np.ndarray:
        quaternion = self.columns_of("field.qx",
                                     "field.qy",
                                     "field.qz",
                                     "field.qw")

        return Rotation.from_quat(quaternion)

    @property
    def acceleration(self) -> np.ndarray:
        return self.columns_of("field.ax",
                               "field.ay",
                               "field.az")

    @property
    def angular_velocity(self) -> np.ndarray:
        return self.columns_of("field.gx",
                               "field.gy",
                               "field.gz")

    @property
    def magnetic_field(self) -> np.ndarray:
        return self.columns_of("field.mx",
                               "field.my",
                               "field.mz")

    @property
    def gyro_bias(self) -> np.ndarray:
        return self.columns_of("field.bx",
                               "field.by",
                               "field.bz")

    @property
    def temperature(self) -> np.ndarray:
        return self.column("field.temp")
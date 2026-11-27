from scipy.spatial.transform import Rotation

import numpy as np

from ...sensor_data import SensorData


class ROSIMUData(SensorData):

    @property
    def orientation(self) -> Rotation:
        return self.quaternion("field.orientation")

    @property
    def acceleration(self) -> np.ndarray:
        return self.vector("field.linear_acceleration")

    @property
    def angular_velocity(self) -> np.ndarray:
        return self.vector("field.angular_velocity")

    @property
    def orientation_covariance(self) -> np.ndarray:
        return self.indexed("field.orientation_covariance").reshape(-1, 3, 3)

    @property
    def acceleration_covariance(self) -> np.ndarray:
        return self.indexed("field.linear_acceleration_covariance").reshape(-1, 3, 3)

    @property
    def angular_velocity_covariance(self) -> np.ndarray:
        return self.indexed("field.angular_velocity_covariance").reshape(-1, 3, 3)
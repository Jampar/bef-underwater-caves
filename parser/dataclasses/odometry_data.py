
import numpy as np

from scipy.spatial.transform import Rotation
from ..sensor_data            import SensorData


class OdometryData(SensorData):

    @property
    def position(self) -> np.ndarray:
        return self.vector("field.pose.pose.position")

    @property
    def orientation(self) -> Rotation:
        return self.quaternion("field.pose.pose.orientation")

    @property
    def linear_velocity(self) -> np.ndarray:
        return self.vector("field.twist.twist.linear")

    @property
    def angular_velocity(self) -> np.ndarray:
        return self.vector("field.twist.twist.angular")

    @property
    def pose_covariance(self) -> np.ndarray:
        return self.indexed("field.pose.covariance").reshape(-1, 6, 6)

    @property
    def twist_covariance(self) -> np.ndarray:
        return self.indexed("field.twist.covariance").reshape(-1, 6, 6)
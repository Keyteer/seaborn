# Import seaborn objects
from .rcmod import *  # noqa: F401,F403
from .utils import *  # noqa: F401,F403
from .palettes import *  # noqa: F401,F403
from .relational import *  # noqa: F401,F403
from .regression import *  # noqa: F401,F403
from .categorical import *  # noqa: F401,F403
from .distributions import *  # noqa: F401,F403
from .matrix import *  # noqa: F401,F403
from .miscplot import *  # noqa: F401,F403
from .axisgrid import *  # noqa: F401,F403
from .widgets import *  # noqa: F401,F403
from .colors import xkcd_rgb, crayons  # noqa: F401
from . import cm  # noqa: F401

# Capture the original matplotlib rcParams
import matplotlib as mpl
_orig_rc_params = mpl.rcParams.copy()

# Define the seaborn version
__version__ = "0.14.0.dev0"


def set_memory_efficient(enabled: bool = True) -> None:
    """
    Configure memory-efficient data handling for large datasets.
    
    When enabled, seaborn will avoid copying input data when possible, which can
    significantly reduce memory usage for large datasets. However, this may cause
    unexpected behavior if the original data is modified during plotting.
    
    Parameters
    ----------
    enabled : bool, default=True
        Whether to enable memory-efficient mode.
        
    Notes
    -----
    This setting affects the new `objects` interface plotting functions.
    Traditional seaborn functions are not affected by this setting.
    
    Examples
    --------
    Enable memory-efficient mode for plotting large datasets:
    
    >>> import seaborn as sns
    >>> sns.set_memory_efficient(True)
    
    Disable memory-efficient mode (default behavior):
    
    >>> sns.set_memory_efficient(False)
    """
    from seaborn._core.plot import Plot
    Plot.config.memory_efficient = enabled


def get_memory_efficient() -> bool:
    """
    Get the current memory efficiency setting.
    
    Returns
    -------
    bool
        Whether memory-efficient mode is currently enabled.
    """
    from seaborn._core.plot import Plot
    return Plot.config.memory_efficient

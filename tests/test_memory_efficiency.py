"""
Tests for the memory efficiency configuration feature in seaborn.
"""

import pytest
import numpy as np
import pandas as pd

import seaborn as sns
from seaborn.objects import Plot, Dot, Jitter, Shift


class TestMemoryEfficiency:
    """Test cases for memory efficiency configuration."""

    def setup_method(self):
        """Reset configuration before each test."""
        sns.set_memory_efficient(False)
        self.original_data = pd.DataFrame({
            'x': [1, 2, 3, 4, 5],
            'y': [2, 4, 1, 3, 5],
            'group': ['A', 'B', 'A', 'B', 'A']
        })

    def teardown_method(self):
        """Reset configuration after each test."""
        sns.set_memory_efficient(False)

    def test_memory_efficient_setting(self):
        """Test that the memory efficient setting can be changed."""
        # Default should be False
        assert sns.get_memory_efficient() is False
        
        # Set to True
        sns.set_memory_efficient(True)
        assert sns.get_memory_efficient() is True
        
        # Set back to False
        sns.set_memory_efficient(False)
        assert sns.get_memory_efficient() is False

    def test_config_object_access(self):
        """Test direct access to the PlotConfig object."""
        from seaborn._core.plot import Plot
        
        # Check initial state
        assert Plot.config.memory_efficient is False
        
        # Change via config object
        Plot.config.memory_efficient = True
        assert sns.get_memory_efficient() is True
        
        # Change via convenience function
        sns.set_memory_efficient(False)
        assert Plot.config.memory_efficient is False

    def test_plot_creation_with_memory_efficient(self):
        """Test that plots can be created in both modes."""
        # Test default mode
        sns.set_memory_efficient(False)
        p1 = Plot(self.original_data, x="x", y="y").add(Dot())
        plotter1 = p1.plot()
        assert plotter1 is not None
        
        # Test memory efficient mode  
        sns.set_memory_efficient(True)
        p2 = Plot(self.original_data, x="x", y="y").add(Dot())
        plotter2 = p2.plot()
        assert plotter2 is not None

    def test_moves_with_memory_efficient(self):
        """Test that Move operations work with memory efficient mode."""
        sns.set_memory_efficient(True)
        
        # Test Jitter
        p1 = Plot(self.original_data, x="x", y="y").add(Dot(), Jitter(0.1))
        plotter1 = p1.plot()
        assert plotter1 is not None
        
        # Test Shift
        p2 = Plot(self.original_data, x="x", y="y").add(Dot(), Shift(x=0.1))
        plotter2 = p2.plot()
        assert plotter2 is not None

    def test_copy_dataframe_if_needed_function(self):
        """Test the helper function directly."""
        from seaborn._core.data import _copy_dataframe_if_needed
        from seaborn._core.plot import Plot
        
        df = pd.DataFrame({'x': [1, 2, 3], 'y': [4, 5, 6]})
        
        # With memory efficient disabled (default)
        Plot.config.memory_efficient = False
        result = _copy_dataframe_if_needed(df)
        assert result is not df  # Should be a copy
        assert result.equals(df)  # But content should be the same
        
        # With memory efficient enabled
        Plot.config.memory_efficient = True
        result = _copy_dataframe_if_needed(df)
        assert result is df  # Should be the same object

    def test_data_integrity(self):
        """Test that data integrity is maintained in both modes."""
        expected_x = self.original_data['x'].tolist()
        expected_y = self.original_data['y'].tolist()
        
        for memory_efficient in [False, True]:
            sns.set_memory_efficient(memory_efficient)
            
            # Create plot
            p = Plot(self.original_data, x="x", y="y", color="group").add(Dot())
            plotter = p.plot()
            
            # Verify original data hasn't changed
            assert self.original_data['x'].tolist() == expected_x
            assert self.original_data['y'].tolist() == expected_y
            
            # Clean up the figure
            import matplotlib.pyplot as plt
            plt.close(plotter._figure)

    def test_faceting_with_memory_efficient(self):
        """Test that faceting works with memory efficient mode."""
        sns.set_memory_efficient(True)
        
        # Create a larger dataset for faceting
        df = pd.DataFrame({
            'x': np.random.randn(100),
            'y': np.random.randn(100),
            'col': np.random.choice(['A', 'B'], 100),
            'row': np.random.choice(['X', 'Y'], 100)
        })
        
        # Test column faceting
        p = Plot(df, x="x", y="y").facet(col="col").add(Dot())
        plotter = p.plot()
        assert plotter is not None
        
        import matplotlib.pyplot as plt
        plt.close(plotter._figure)
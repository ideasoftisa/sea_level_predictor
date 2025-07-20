import sea_level_predictor

def test_plot():
    fig = sea_level_predictor.draw_plot()
    assert fig is not None
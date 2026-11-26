import polars as pl
from datetime import datetime

data = pl.DataFrame(
    {
        "time": pl.datetime_range(
                datetime(2026, 1, 1, 0, 0, 0),
                datetime(2026, 12, 31, 23, 59, 59),
                interval="1d",
                eager=True
            )
    }
).with_columns(
    pl.lit(0)
)

print(
    data
    .group_by_dynamic("time", start_by="datapoint_end", every="2d")
    .agg(
        pl.len()
    )
)
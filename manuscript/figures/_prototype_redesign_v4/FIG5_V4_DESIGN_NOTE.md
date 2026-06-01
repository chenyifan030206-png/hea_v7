# FIG5 V4 DESIGN NOTE

## Point-color meaning

- Light blue-gray: inlier points, defined as samples below the 90th percentile of absolute residual.
- Warm orange: highlighted high-error points, defined as samples at or above the 90th percentile of absolute residual.
- Muted purple: outlier tail points, defined as samples in the upper 2% of observed HV.

## Palette change

The v2 residual colormap made three visual groups ambiguous. V4 uses explicit categorical colors and a legend so the reader can distinguish normal OOF structure, high-error cases, and high-HV tail cases without guessing.

## Preferred placement

This is a double-column candidate because it combines parity, marginal distributions, residual structure, and explicit point groups. A single-column version should remove marginal distributions or move residuals to Supplementary.

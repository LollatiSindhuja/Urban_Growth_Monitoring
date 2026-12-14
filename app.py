import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from PIL import Image

try:
    import rasterio
except ImportError:
    rasterio = None

st.set_page_config(
    page_title="Hyderabad Urban Growth Dashboard",
    layout="wide"
)

# ============================================================
# 1. HISTORICAL DATA
# ============================================================

OBSERVATION_YEARS = list(range(1990, 2027))

OBSERVED_AREAS = [
    190.4893, 200.3393, 224.7350, 231.8038, 244.9362,
    260.2715, 292.5319, 321.5894, 353.3637, 360.4675,
    382.1402, 446.8339, 454.6259, 469.1134, 503.9358,
    524.7797, 541.0580, 569.9959, 590.4118, 608.0513,
    621.4526, 662.8520, 687.3769, 699.9782, 727.1604,
    733.3190, 738.8441, 748.1443, 756.2958, 776.5757,
    785.2616, 801.2012, 812.6596, 849.0187, 876.0710,
    917.0731, 944.4278
]

# ============================================================
# 2. ANNUAL AREA SERIES
# ============================================================

ANNUAL_YEARS = list(range(1990, 2027))

annual_areas = np.array(OBSERVED_AREAS, dtype=float)

# ============================================================
# 3. FUTURE AREA PREDICTION
# ============================================================

FUTURE_YEARS = [2027, 2028, 2029, 2030]

# Linear regression using historical annual values
slope, intercept = np.polyfit(
    ANNUAL_YEARS,
    annual_areas,
    1
)

predicted_areas = (
    slope * np.array(FUTURE_YEARS) + intercept
)

# Combine historical and predicted values
ALL_YEARS = ANNUAL_YEARS + FUTURE_YEARS

ALL_AREAS = np.concatenate([
    annual_areas,
    predicted_areas
])

record_types = (
    ["Historical"] * len(ANNUAL_YEARS)
    + ["Predicted"] * len(FUTURE_YEARS)
)

df = pd.DataFrame({
    "Year": ALL_YEARS,
    "Built-up area (km²)": ALL_AREAS,
    "Record type": record_types
})

# ============================================================
# 4. IMAGE FOLDERS
# ============================================================

ROOT = Path(__file__).parent / "data"

RGB_DIR = ROOT / "rgb"
LC_DIR = ROOT / "landcover"

SUPPORTED = {
    ".png", ".jpg", ".jpeg", ".tif", ".tiff"
}


def find_year_image(folder, year):

    if not folder.exists():
        return None

    for p in folder.iterdir():

        if (
            p.is_file()
            and p.suffix.lower() in SUPPORTED
            and str(year) in p.stem
        ):
            return p

    return None


# ============================================================
# 5. READ IMAGES
# ============================================================

def read_image(path):

    if path is None:
        return None, None

    if path.suffix.lower() in {
        ".png", ".jpg", ".jpeg"
    }:
        return np.asarray(Image.open(path)), None

    if rasterio is None:
        return None, "Install rasterio: pip install rasterio"

    try:

        with rasterio.open(path) as src:

            if src.count >= 3:

                arr = src.read([1, 2, 3]).astype("float32")

                out = np.zeros_like(arr)

                for i in range(3):

                    band = arr[i]
                    valid = np.isfinite(band)

                    if valid.any():

                        lo, hi = np.percentile(
                            band[valid], [2, 98]
                        )

                        if hi > lo:

                            out[i] = np.clip(
                                (band - lo) / (hi - lo),
                                0, 1
                            )

                out = np.transpose(out, (1, 2, 0))

                return out, None

            arr = src.read(1, masked=True).filled(np.nan)

            return arr, "single_band"

    except Exception as e:

        return None, str(e)


# ============================================================
# 6. DISPLAY IMAGES WITH YEAR LABELS
# ============================================================

def show_raster(path, title, landcover=False):

    if path is None:

        st.info(
            f"No image available for {title}. "
            "Check the corresponding image folder."
        )

        return

    arr, note = read_image(path)

    if arr is None:

        st.warning(note)
        return

    fig, ax = plt.subplots(figsize=(7, 5))

    if note == "single_band" or arr.ndim == 2:

        cmap = "tab20" if landcover else "viridis"

        im = ax.imshow(arr, cmap=cmap)

        if not landcover:
            fig.colorbar(im, ax=ax)

    else:

        ax.imshow(arr)

    # Visible year label
    ax.set_title(
        title,
        fontsize=16,
        fontweight="bold",
        pad=12
    )

    ax.axis("off")

    st.pyplot(fig, use_container_width=True)

    plt.close(fig)


# ============================================================
# 7. DASHBOARD TITLE
# ============================================================

st.title("Hyderabad Urban Growth Monitoring and Prediction")


# ============================================================
# 8. SIDEBAR YEAR SELECTION
# ============================================================

with st.sidebar:

    st.header("Dashboard Controls")

    # Main year selection
    year = st.selectbox(
        "Select Year",
        ALL_YEARS,
        index=ALL_YEARS.index(2025)
    )

    st.markdown("---")

    st.caption(
        "Historical years: 1990–2026 | "
        "Predicted years: 2027–2030"
    )

    # ========================================
    # 9. YEAR COMPARISON SELECTION
    # ========================================

    st.markdown("---")

    st.header("Year Comparison")

    from_year = st.selectbox(
        "Select Starting Year",
        ANNUAL_YEARS,
        index=0,
        key="comparison_from_year"
    )

    to_year = st.selectbox(
        "Select Ending Year",
        ANNUAL_YEARS,
        index=len(ANNUAL_YEARS) - 1,
        key="comparison_to_year"
    )


# ============================================================
# 10. SELECTED YEAR AREA
# ============================================================

selected_row = df[df["Year"] == year].iloc[0]

area = float(selected_row["Built-up area (km²)"])

status = selected_row["Record type"]

c1, c2, c3 = st.columns(3)

c1.metric(
    "Selected Year",
    str(year)
)

c2.metric(
    "Built-up Area (km²)",
    f"{area:,.2f}"
)

c3.metric(
    "Data Status",
    status
)


# ============================================================
# 11. RGB AND LANDCOVER IMAGES
# ============================================================

if year <= 2026:

    left, right = st.columns(2)

    with left:

        rgb_path = find_year_image(RGB_DIR, year)

        show_raster(
            rgb_path,
            f"RGB_{year}"
        )

    with right:

        lc_path = find_year_image(LC_DIR, year)

        show_raster(
            lc_path,
            f"Landcover_{year}",
            landcover=True
        )

else:

    st.caption(
        "Satellite images are displayed for historical years only. "
        "Future years show built-up area predictions."
    )
    
# ============================================================
# 12. YEAR COMPARISON
# ============================================================

st.subheader("Year Comparison")

a1, a2 = st.columns(2)

for col, yr in [(a1, from_year), (a2, to_year)]:

    with col:

        st.markdown(f"### Year: {yr}")

        show_raster(
            find_year_image(RGB_DIR, yr),
            f"RGB ({yr})"
        )

        show_raster(
            find_year_image(LC_DIR, yr),
            f"Land-cover ({yr})",
            landcover=True
        )


# ============================================================
# 13. BUILT-UP AREA GROWTH GRAPH
# ============================================================

st.subheader("Built-up Area Growth and Future Prediction")

fig, ax = plt.subplots(figsize=(12, 5))

historical_df = df[df["Year"] <= 2026]

future_df = df[df["Year"] >= 2026]

ax.plot(
    historical_df["Year"],
    historical_df["Built-up area (km²)"],
    marker="o",
    label="Historical annual series"
)

ax.plot(
    future_df["Year"],
    future_df["Built-up area (km²)"],
    marker="o",
    linestyle="--",
    label="Future prediction"
)

ax.axvline(
    2026,
    linestyle=":",
    label="Prediction begins"
)

ax.set_xlabel("Year")
ax.set_ylabel("Built-up Area (km²)")

ax.set_xticks(
    list(range(1990, 2031, 2))
)

ax.grid(True, alpha=0.3)

ax.legend()

st.pyplot(fig, use_container_width=True)

plt.close(fig)

# ============================================================
# 14. DOWNLOAD AREA DATA
# ============================================================

st.download_button(
    "Download Historical and Predicted Area CSV",

    data=df.to_csv(index=False).encode("utf-8"),

    file_name="hyderabad_urban_growth_1990_2030.csv",

    mime="text/csv"
)

# ============================================================
# 15. PROJECT VIDEO
# ============================================================

st.markdown("---")

st.subheader("Hyderabad Urban Growth Video")

VIDEO_PATH = ROOT / "video.mp4"

if VIDEO_PATH.exists():

    st.video(str(VIDEO_PATH))

else:

    st.warning(
        "Video not found. Please place video.mp4 inside the data folder."
    )
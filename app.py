
import streamlit as st
import csv
import io
from pathlib import Path
from datetime import datetime

from file_monitor import (
    scan_folder,
    save_baseline,
    load_baseline,
    compare_files
)

st.set_page_config(
    page_title="FileSentinel",
    page_icon="🔐",
    layout="wide"
)

st.title("🔐 FileSentinel")
st.subheader("File Integrity Monitoring & Change Detection")

st.write(
    "Monitor files and identify unexpected changes "
    "using SHA-256 fingerprints."
)

folder = st.text_input(
    "Folder to monitor",
    value="test_files"
)

st.divider()

# Create baseline
if st.button("Create Baseline", type="primary"):

    if not Path(folder).is_dir():
        st.error("Folder does not exist.")

    else:
        files = scan_folder(folder)
        save_baseline(files)

        st.session_state["scan_results"] = None

        st.success(
            f"Baseline created with {len(files)} files."
        )


# Scan files
if st.button("Scan Files"):

    if not Path(folder).is_dir():
        st.error("Folder does not exist.")

    else:
        old_files = load_baseline()

        if old_files is None:
            st.warning("Create a baseline first.")

        else:
            new_files = scan_folder(folder)

            changes = compare_files(
                old_files,
                new_files
            )

            st.session_state["scan_results"] = {
                "changes": changes,
                "new_files": new_files,
                "scanned_at": datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                )
            }


# Display results
results = st.session_state.get("scan_results")

if results is not None:

    changes = results["changes"]

    st.divider()
    st.header("📊 Scan Results")

    st.caption(
        "Scanned at: " + results["scanned_at"]
    )

    statuses = [
        "UNCHANGED",
        "MODIFIED",
        "ADDED",
        "DELETED"
    ]

    counts = {
        status: list(changes.values()).count(status)
        for status in statuses
    }

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Unchanged", counts["UNCHANGED"])
    col2.metric("Modified", counts["MODIFIED"])
    col3.metric("Added", counts["ADDED"])
    col4.metric("Deleted", counts["DELETED"])

    table = [
        {"File": name, "Status": status}
        for name, status in changes.items()
    ]

    st.dataframe(
        table,
        use_container_width=True
    )

    # Generate CSV report
    csv_output = io.StringIO()

    writer = csv.DictWriter(
        csv_output,
        fieldnames=["File", "Status", "Scan Time"]
    )

    writer.writeheader()

    for item in table:
        writer.writerow({
            "File": item["File"],
            "Status": item["Status"],
            "Scan Time": results["scanned_at"]
        })

    st.download_button(
        label="⬇ Download Scan Report",
        data=csv_output.getvalue(),
        file_name="FileSentinel_Scan_Report.csv",
        mime="text/csv"
    )

    # Approve detected changes
    if any(
        status != "UNCHANGED"
        for status in changes.values()
    ):

        st.warning(
            "Changes detected. Review before approving."
        )

        if st.button("Approve Changes & Update Baseline"):

            save_baseline(results["new_files"])

            st.session_state["scan_results"] = None

            st.success("Baseline updated successfully!")

            st.rerun()

    else:
        st.success("All monitored files are unchanged.")

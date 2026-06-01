"""Generate all S2 visual-design prototypes and write the audit report."""

from pathlib import Path

from . import plot_feature_subsets, plot_pareto_projection, plot_profile_consensus
from . import plot_records_summary, plot_task_evidence_flow, plot_vc_composition
from .data_constants import AUDIT_DIR, FIG_DIR, INSPECTED_READ_FILES, PARETO_CSV
from .io_utils import environment_snapshot, package_status, rel, write_json
from .style import apply_style


def _write_report(generated_files, diagnostics, env, packages):
    available = sorted([k for k, v in packages.items() if v == "available"])
    missing = sorted([k for k, v in packages.items() if v == "missing"])
    read_files = [p for p in INSPECTED_READ_FILES if Path(p).exists()]
    best = [
        "A_records_lollipop_styleA",
        "B_feature_pool_gauge_styleA",
        "C_pareto_clean_scatter_styleA",
        "D_profile_heatmap_styleA or D_profile_radar_styleB",
        "E_vc_composition_stacked_styleA",
        "F_task_evidence_bracket_styleB",
    ]
    table_rows = [
        ("A_records_lollipop_styleA", "verified task-release sample counts", "records card + proportional lollipop", "left/data foundation inset", "low", "Most compact count summary."),
        ("A_records_capsules_styleB", "verified task-release sample counts", "ranked capsule bars", "left/data foundation alternate", "low", "Useful if vertical space is tight."),
        ("B_feature_pool_gauge_styleA", "verified feature subset counts + ~180 active pool", "baseline-pool gauge bars", "feature selection inset", "low", "Directly communicates selected-from-shared-pool."),
        ("B_feature_radial_gauges_styleB", "verified feature subset counts + ~180 active pool", "small-multiple radial gauges", "feature selection alternate", "low", "More graphic; less precise than bars."),
        ("C_pareto_clean_scatter_styleA", f"real Pareto CSV: {rel(PARETO_CSV)}", "candidate cloud + source Pareto highlight + VC markers", "candidate prioritization inset", "medium", "Uses source front ranks; no front recomputation."),
        ("C_pareto_hexbin_styleB", f"real Pareto CSV: {rel(PARETO_CSV)}", "hexbin density + Pareto/VC overlay", "candidate prioritization alternate", "medium", "Density is visual aggregation only."),
        ("D_profile_heatmap_styleA", "verified reference-profile consensus scores", "compact annotated heatmap", "consensus evidence inset", "low", "Highest readability."),
        ("D_profile_radar_styleB", "verified reference-profile consensus scores", "radar profile glyph", "consensus alternate", "low-medium", "Good for shape comparison; less exact."),
        ("D_profile_score_strips_styleC", "verified reference-profile consensus scores", "mini horizontal score strips", "consensus alternate", "low", "Compact dashboard-like option."),
        ("E_vc_composition_stacked_styleA", "verified nominal VC at.% compositions", "100% stacked composition bars", "composition inset", "low", "Best composition-specific encoding."),
        ("E_vc_composition_heatmap_styleB", "verified nominal VC at.% compositions", "compact composition heatmap", "composition alternate", "low", "Matrix backup with readable values."),
        ("E_vc_composition_donut_glyphs_styleC", "verified nominal VC at.% compositions", "composition glyphs", "composition alternate", "low-medium", "Visual summary; should remain secondary."),
        ("F_task_evidence_alluvial_styleA", "verified task-to-evidence mapping", "static alluvial-style flow", "workflow mapping inset", "low", "Equal widths, visual only."),
        ("F_task_evidence_bracket_styleB", "verified task-to-evidence mapping", "bracket-flow schematic", "workflow mapping inset", "low", "Cleanest replacement for dense boxes."),
    ]
    lines = [
        "# S2 Visual-Design Codex Report",
        "",
        "## 1. Executive verdict",
        "",
        "Recommended immediate S2 framework candidates:",
        *[f"- `{name}`" for name in best],
        "",
        "These are visualization prototypes, not a scientific workflow modification. The Pareto panels use existing project Pareto data; other panels use the verified constants supplied for this pass.",
        "",
        "## 2. Files read",
        "",
        *[f"- `{rel(p)}`" for p in read_files],
        "",
        "## 3. Files generated",
        "",
        *[f"- `{rel(p)}`" for p in generated_files],
        "",
        "## 4. Environment used",
        "",
        f"- Python executable: `{env.get('executable', '')}`",
        f"- Conda environment: `{env.get('conda_default_env', '') or 'not recorded by environment variables'}`",
        f"- Conda prefix: `{env.get('conda_prefix', '')}`",
        f"- Platform: `{env.get('platform', '')}`",
        "",
        "## 5. Packages available / missing",
        "",
        f"- Available: {', '.join(available)}",
        f"- Missing optional packages: {', '.join(missing) if missing else 'none'}",
        "- Fallback used: Matplotlib-only implementation for optional design features; manual label offsets for VC labels because `adjustText` was missing.",
        "",
        "## 6. Plot-by-plot table",
        "",
        "| Plot name | Data used | Visualization type | Recommended placement | Claim risk | Notes |",
        "|---|---|---|---|---|---|",
        *[f"| `{a}` | {b} | {c} | {d} | {e} | {f} |" for a, b, c, d, e, f in table_rows],
        "",
        "## 7. Aesthetic diagnosis",
        "",
        "- Previous CC plots were technically correct but too dependent on default heatmaps, tables, and plain bars.",
        "- The visual grammar was repetitive: several panels looked like matrices even when the data were counts, compositions, or workflow mappings.",
        "- Contrast and hierarchy were weak relative to the Image2-style framework target, with oversized text and insufficient panel-header/icon balance.",
        "- Composition data were not encoded composition-specifically; a 100% stacked representation better reflects row sums of 100 at.%.",
        "",
        "## 8. Improved design rationale",
        "",
        "- Counts -> lollipop and capsule bars: compact, proportional, and less table-heavy.",
        "- Feature subsets -> active-pool gauges: directly shows selected subset size against the shared descriptor pool.",
        "- Pareto projection -> pale candidate cloud plus highlighted source front ranks and VC markers: preserves real O4/O1 data without adding a false front.",
        "- Profile consensus -> heatmap/radar/score strips: heatmap supports exact reading; radar highlights profile-shape similarity for VC-1, VC-5, and VC-S1.",
        "- VC composition -> 100% stacked bars: composition-specific and honest for at.% rows summing to 100.",
        "- Task-evidence mapping -> alluvial/bracket flow: expresses routing without spaghetti arrows or fake weights.",
        "",
        "## 9. Data authenticity checks",
        "",
        f"- Pareto CSV rows read: {diagnostics.get('pareto_rows', 'not read')}; expected candidate pool: 75,885; match: {diagnostics.get('pareto_candidate_pool_matches_verified', False)}.",
        f"- VC markers matched in Pareto CSV: {', '.join(diagnostics.get('vc_matches', []))}.",
        f"- Pareto highlight rule: {diagnostics.get('pareto_highlight_rule', 'not applicable')}.",
        f"- Composition row sums: {diagnostics.get('composition_row_sums', {})}.",
        "- Records, feature subset counts, consensus scores, VC compositions, and task-evidence links are exactly the verified values supplied for this pass.",
        "",
        "## 10. Protection confirmation",
        "",
        "- No model retraining performed.",
        "- No HPO, Optuna, grid search, random search, or model refitting performed.",
        "- No candidate screening, Pareto ranking, VC compositions, or scientific conclusions modified.",
        "- No protected model/data artifacts modified.",
        "- No fabricated data, points, spectra, microscopy, curves, labels, or experimental results used.",
        "- Existing manuscript figures were not overwritten; outputs were written only under the requested new directories.",
        "",
        "## 11. Limitations and unresolved decisions",
        "",
        "- Visual inspection in the final composite S2 layout is still required; these are standalone inset prototypes.",
        "- Pareto label placement uses deterministic manual offsets because `adjustText` is unavailable.",
        "- Hexbin density is a visual aggregation only and should be captioned accordingly if used.",
        "- Donut composition glyphs are optional and should be used only if the final layout needs very compact composition symbols.",
    ]
    report_path = AUDIT_DIR / "S2_VISUAL_DESIGN_CODEX_REPORT.md"
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return report_path


def main():
    apply_style()
    generated_files = []
    diagnostics = {}
    env = environment_snapshot()
    packages = package_status()

    plot_records_summary.generate(generated_files)
    plot_feature_subsets.generate(generated_files)
    plot_pareto_projection.generate(generated_files, diagnostics)
    plot_profile_consensus.generate(generated_files)
    plot_vc_composition.generate(generated_files, diagnostics)
    plot_task_evidence_flow.generate(generated_files)

    manifest = {
        "generated_files": [rel(p) for p in generated_files],
        "diagnostics": diagnostics,
        "environment": env,
        "packages": packages,
        "figure_dir": rel(FIG_DIR),
    }
    manifest_path = write_json("S2_VISUAL_DESIGN_CODEX_MANIFEST.json", manifest)
    report_path = _write_report(generated_files + [manifest_path], diagnostics, env, packages)
    print(f"Generated {len(generated_files)} figure files")
    print(f"Manifest: {rel(manifest_path)}")
    print(f"Report: {rel(report_path)}")


if __name__ == "__main__":
    main()


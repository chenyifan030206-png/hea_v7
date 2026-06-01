from __future__ import annotations

from hea_v7.powder_recipe import shortlist_frame, write_shortlist_markdown
from hea_v7.contracts import REPORTS


def main() -> None:
    shortlist = shortlist_frame()
    shortlist.to_csv(REPORTS / "final_experimental_shortlist_v3.csv", index=False)
    write_shortlist_markdown(shortlist)
    print("Experimental shortlist v3 freeze complete")
    print(f"candidates={len(shortlist)}")
    print("must_do=" + ",".join(shortlist[shortlist["must_do_flag"].astype(str).str.lower().eq("yes")]["role"]))


if __name__ == "__main__":
    main()


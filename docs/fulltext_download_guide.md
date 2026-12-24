# Getting the full texts

How to download the PDFs of every paper that passed title and abstract screening, and get them into the folder and file names the [extraction manual](extraction_manual.md) expects. Settings were checked against the Zotero and UVic pages listed at the end on 22 December 2026.

## 1. What is needed

- **UVic network access.** Zotero's "Find Full Text" only sees subscriptions when the computer has a UVic address: campus wifi, or the UVic VPN (Cisco Secure Client, server `vpn.uvic.ca`, group "3 - Student"). It does **not** work through the library's web login (EZproxy). With that alone it finds open-access copies only.
- **Zotero** and the **Zotero Connector** browser extension, from zotero.org/download.
- **Space.** Zotero keeps its own copy of each PDF on the computer. The named copies for extraction can go on a USB stick or stay on the computer. Leave Zotero's data folder on the computer, because its database can be damaged if a drive is unplugged while Zotero is open.

The OpenURL resolver setting does not affect "Find Full Text", so it can be left alone.

## 2. Files

`build_fulltext_list.py` writes these to `data/interim/fulltext/`:

| File | Content |
| :-- | :-- |
| `fulltext_list.csv` | One row per paper: record id, citation, DOI, open-access status, batch, flags |
| `zotero_import.ris` | The same papers, for Zotero |
| `zotero_import_batch_<first>-<last>.ris` | Only the papers added later (`add_papers.py`) |
| `free_copies.csv` | Free copies of missing papers (`find_free_copies.py`) |
| `doi_additions.csv` | DOIs found for papers that had none (`find_missing_dois.py`) |

`record_id` is the module and the ASReview record id (`HT_0123`). Papers found outside the searches have no ASReview id and get an X number from their row in the additions file (`NT_X07`).

Each paper has a batch. Batch 00 is a test of 10 papers, half open access and half subscription. The next batches are open access, then subscription papers, at most 75 each, with publishers spread evenly so that no single one gets many requests in a row. Papers without a DOI are tagged `no DOI` and are found by hand.

Papers found after the list was made (reference lists, known studies) go in with `add_papers.py`. It skips papers that are listed already, gives the new ones the next batch numbers, those with a free copy first, and leaves the old batches as they are. In Zotero, import only the new `zotero_import_batch_...` file. Importing `zotero_import.ris` again would duplicate the library.

```
python src/fulltext/add_papers.py --additions path/to/reference_list_additions.csv
```

## 3. Set up Zotero (once)

1. Settings > Sync: turn off file syncing. The free Zotero plan is too small for this many PDFs.
2. Settings > General > File Renaming: keep automatic renaming on, and set the template to

   ```
   {{ if callNumber }}{{ callNumber }}{{ else }}{{ firstCreator suffix=" - " }}{{ year suffix=" - " }}{{ title truncate="100" }}{{ endif }}
   ```

   The import file puts the record id in the Call Number field, so PDFs are named `HT_0123.pdf`. Other items in the library keep Zotero's normal names.
3. File > Import > `zotero_import.ris`, into a new collection.
4. Check one item: the Call Number is its record id, and it has a batch tag.

## 4. Download

1. Connect to campus wifi or the VPN.
2. In the tag list (bottom left), click `batch 00`. Select all items, right-click, and choose **Find Full Text**.
3. Look at the result before going on. If the open-access papers arrive and the subscription ones don't, Zotero is not seeing the UVic address.
4. Continue one batch at a time, at most two or three batches a day. If a publisher shows a CAPTCHA or an access warning, stop and leave it until the next day. Don't restart the batch straight away.

## 5. File and check what arrived

```
python src/fulltext/collect_pdfs.py --source ~/Zotero/storage --source data/raw/fulltext_inbox --dest data/raw/fulltext --batch 01
```

The script works out which paper each PDF is from its title or DOI, whatever the file is called, and copies it as `<record_id>.pdf`. It flags files that look wrong (login page, wrong paper, preview only, scan, same file twice). It never guesses: a PDF it can't match to exactly one paper is listed as "not recognised". Rename that one to `<record_id>.pdf` and run the script again.

`--dest` can be a USB stick, e.g. `/Volumes/<name>/fulltext`. Then give that folder as `--pdf-dir` to the extraction scripts.

## 6. Papers that are still missing

Don't add, drag or delete anything in Zotero for these. The pipeline only needs the PDF.

1. Look up free copies, then run the command in section 5 again so that they appear as links:

   ```
   python src/fulltext/find_free_copies.py
   ```

2. Open `data/interim/fulltext/fulltext_missing.html` in the browser, on campus wifi or the VPN. It lists the missing papers of the batch as links, grouped by publisher.
3. Save each PDF into `data/raw/fulltext_inbox` with whatever name it has. It is quicker to set that folder as the browser's download folder for the session.
4. No access: search the title in UVic Library Search. Still nothing: request it by [interlibrary loan](https://search.library.uvic.ca/discovery/blankIll?vid=01VIC_INST:01UVIC). It is free for students and articles arrive by email as PDFs. Undergraduates can only borrow from Canadian libraries unless a professor signs a permission letter.
5. Run the command in section 5 again.
6. If a paper can't be found anywhere, write `unavailable` in the `manual_status` column of `fulltext_status.csv`. It is then excluded at full text as "full text not available".

Some free copies are accepted or submitted manuscripts, not the published version (`free_copies.csv` says which). Use the published version when it is available, because numbers can change between versions.

## 7. Before extraction starts

UVic's published guidance doesn't say whether library-licensed PDFs may be uploaded to AI tools. Its research guidance warns that uploading published material may infringe copyright, and that Canadian law on this is unclear. Licences differ by publisher, so ask the library before the main extraction run. Downloading for reading is not affected.

## Sources

- Zotero staff on Find Full Text, proxies and VPN: https://forums.zotero.org/discussion/103321/how-does-find-available-pdf-works
- Zotero file renaming: https://www.zotero.org/support/file_renaming
- Zotero data folder and external drives: https://www.zotero.org/support/preferences/advanced
- UVic VPN: https://www.uvic.ca/systems/services/internettelephone/remoteaccess/index.php
- UVic off-campus access: https://www.uvic.ca/library/find-borrow/connect-from-off-campus/index.php
- UVic interlibrary loan: https://www.uvic.ca/library/find-borrow/interlibrary-loan/index.php
- UVic generative AI in research: https://www.uvic.ca/research-innovation/strategic-initiatives/gen-ai-in-research/index.php

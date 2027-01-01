## [Unreleased]

### Added

### Changed

- `AnalysisSoftware` and `AnalysisType` come from `bonsai_libs.parse.models.enums` instead of a copy in `prp.models.enums`, which was left behind when the per-software parsers moved to bonsai-libs and had since fallen behind it. The copy rejected any software the installed bonsai-libs can parse but the copy did not list, so a manifest naming it failed `PipelineArtifact` validation instead of being forwarded to Bonsai

### Fixed

## [2.0.1]

### Changed

- Depends on bonsai-libs 0.5.0, so uploads include the fields added since 0.4.0: gambitcore species and core genome metrics, ResFinder `ref_database`, STX hits and samtools read pairs

### Fixed

- `bonsai upload --only` looks up the sample's internal id instead of using the external id from the manifest, which failed with "Sample with id ... not found"

## [2.0.0]

### Added

- Added methods for ensuring existance of users and groups.
- Added a result model registry and function for casting JSON results to a result data model.
- Added APIs for registering and excecuting parses from the input software name and version.
- Added parser registry with support for version based parser selection.
- Added added tests for several existing parsers
- Added `--only` flag to `bonsai upload` to overwrite just the results
- `bonsai bootstrap` creates reference genomes, reusing any that already exist
- `bonsai upload` sends each result's subcommand, so samtools `stats`, `coverage` and `bedcov` are stored separately
- `bonsai upload` attaches the samtools coverage and bedcov files to the stats upload
- Added `database_info` to the manifest, carrying each database's `software`, `name` and `version` to Bonsai

### Changed

- Removed the `parse jasen` and `parse format-cdm` subcommands along with the entire `prp.parse` per-software parsing library, the JSON/CDM export helpers (`prp.export`), and the unused schema-migration code (`prp.cli.validate`, `prp.migration`, `prp.models.sample`)
- The per-software parsers moved to `bonsai-libs` (`bonsai_libs.parse`), the shared dependency also used by `bonsai upload`; `prp.pipeline` and `prp.models.manifest`/`prp.models.metadata` remain in bonsai-prp, slimmed down to only build the manifest representation `bonsai upload` needs (no longer the full per-software analysis results)
- CDM input generation (`format-cdm`) moved to `jasentool` as a self-contained feature (`jasentool.cdm`, `jasentool format-cdm`); it does not depend on bonsai-libs or bonsai-prp
- `bonsai-prp` no longer has any result-parsing subcommands; only `bonsai upload` and `bonsai bootstrap` remain
- Changed manifest format to include software version and database info.
- Use shared library for API calls
- Simplified repo structure and data models to increase code legibility.
- All parsers of analysis tools now share the same structure and helper functions.
- Reworked and simplified data models
- Removed `annotate-delly` and `analysis alignment_qc` subcommands that don't concern result processing
- Made `PostAlignQcResult` fields optional so pipelines can output only `n_reads` and `n_read_pairs`; `mean_cov`, `pct_above_x`, `n_mapped_reads`, `quartile1`, `median_cov`, and `quartile3` now default to `None`
- Replaced `PostAlignQcParser` (JSON-based) with `SamtoolsQcParser` which parses `samtools stats` and optional `samtools bedcov` files directly into `PostAlignQcResult`; lives in `bonsai_libs/parse/parsers/post_align_qc.py` while `SamtoolsCovParser` remains in `bonsai_libs/parse/parsers/samtools.py`
- Removed `required_companions` from `SingleAnalysisParser`; the loader now passes `bedcov_path` directly when a bedcov entry is present in the manifest
- Removed IGV track pipeline code (`prp/pipeline/igv.py`) and the standalone `add-igv-annotation-track` CLI command; `IgvAnnotation`/`igv_annotations` on `SampleManifest` and the `IgvAnnotationTrack` output model (`prp/pipeline/types.py`) are still used by `bonsai upload`
- Renamed `gambit` to `gambitcore`, added `kraken`, `plasmidfinder` and `shigatyper` software enums, dropped `shigapass`
- AmrFinder now picks a v3 or v4 parser based on the software version instead of assuming v4 columns
- AmrFinder virulence genes accept the `STX_TYPE` subtype from v4 output
- `release_life_cycle` accepts `validation`
- `FlexibleURI` accepts absolute paths without requiring they exist, just warns if the file's missing
- Manifests identify the reference genome by assembly accession (`reference_genome_accession`) instead of `reference_genome_id`
- `bonsai upload` reuses a sample that already exists with the same external ID
- Annotation tracks are skipped when a sample has no reference genome
- Legacy `postalignqc` results are only uploaded when the manifest has no samtools stats result
- Table metadata is dropped with a warning instead of silently
- Manifests with the old `software_info` key are rejected; rebuild them to get `database_info`
- `bonsai-libs` and `click` are base dependencies
- Depends on bonsai-libs 0.4.0
- `bonsai bootstrap` identifies groups by their `group_key`, as Bonsai generates group IDs
- `bonsai upload` adds the sample to its manifest groups, matched by group key or group ID, and fails when a key is unknown
- Relative IGV track paths are relative to the manifest
- A manifest may name its reference genome with `reference_genome_accession` or `reference_genome_id`; the accession is used when both are present

### Fixed

- Improved error handling and unified some names.
- `SamtoolsQcParser`'s bedcov argument accepts a stream, not just a path
- Docker publish workflow was reading the version from the wrong event and would've tagged images with an empty version; back to reading it from `prp/__version__.py`
- A dry run no longer leaves upload state that blocks the real upload
- `bonsai upload` no longer crashes on a manifest with a sourmash signature but no SKA index
- IGV track formats are read past a `.gz` extension, so TB's `tbdb.bed.gz` uploads

## [1.6.1]

### Added

- Parse the `STX_TYPE` virulence subtype from AMRFinder v4 stx operon results
- Added a `.dockerignore`

### Changed

- `PostAlignQcResult` accepts results with only read counts; `mean_cov`, `pct_above_x`, `n_mapped_reads`, `quartile1`, `median_cov` and `quartile3` are optional

## [1.6.0]

### Fixed

- Parse AMRFinder v4 output, which renamed several columns
- Import `Callable` from `typing` instead of `pysam` in the base model

## [1.5.0]

### Added

- Added support for the Kleborate pipeline
- Add basic mypy configuration to pyproject.toml

### Fixed

- Changed alias for `TypingResultCgMlst.n_missing` to `nMissing`

### Changed

- Made variant input opional for creation of .json file
- Updated PRP commands in README

## [1.4.0]

### Added

- Added parsing of `NanoPlot` results and corresponding test
- Added parsing of `SAMtools coverage` results and corresponding tests
 
### Fixed

### Changed

 - Updated virulencefinder outputs for pytest
 - Changed test fixtures for ecoli stx sample
 - Removed `AmrFinderResistanceGene` as it confuses model
 - Set environment variables to avoid interactive prompts in `Dockerfile` by incl. TZ data
 - Updated `openjdk-17` to `openjdk-25` in `Dockerfile`

## [1.3.4]

### Added

 - Added `target_schema`, `target_schema_version`, `region_schema`, `region_schema_version` & `camlhmp_version` to `sccmec` parser

### Fixed

 - Fixed `sccmec` `region_comment` model
 - Fixed bug if vcf filepath not available
 - Fixed sccmec pytest

### Changed

 - Changed pytest threshhold cutoff in GA workflow

## [1.3.3]

### Added

 - Created function extract accession from reference fasta header
 - Added genome fasta files for igv accn parsing in pytests
 - Added gff and sig files for pytests

### Fixed

 - Replaced `NA` with `None` when `gambitcore` returns no hits
 - Fixed chewbbaca parser log printing every non-integer call
 - Fixed multiple hits `mykrobe` bug
 - Fixed missing parsing of vcf file
 - Fixed software database parsing bug by replacing `process_metadata` with `software_info`

### Changed

 - Changed config model making `gambitcore` filepath optional
 - Changed `GambitcoreQcResult` model regarding expected `gambitcore` output

## [1.3.2]

### Added

### Fixed

 - Fixed error when no ref genome is provided
 - Fixed `sccmec` bug when comments section is `None`
 - Fixed upload to group bug

### Changed

 - Added numpy version to `pyproject.toml` dependencies
 - Updated 500 error catch message regarding missing group in Bonsai

## [1.3.1]

### Added

 - Added `id` field to CDM-bound qc-data objects

### Fixed

 - Fixed inclusion of serotype results into json output

### Changed

 - Changed config model format for `sourmash_signature`

## [1.3.0]

### Added

 - Added `sccmec` parsing, models and tests

### Fixed

 - Fixed `shigapass` expected model
 - Fixed `spatyer` model expectation bug

### Changed

## [1.2.1]

### Added

 - Added `igv.py` for getting igv related filepaths
 - Added `reference_genome`, `read_mapping` & `genome_annotation` to results

## [1.2.0]

### Added

 - Metadata can be added to samples through the sample config.
 - Added `assay` and `release_life_cycle` to `PipelineInfo`
 - Added `config.py` for migration
 - Added parser for `gambitcore`
 - Added tests and test files for `gambitcore`

### Fixed

 - Fixed `workflow_name` no longer calls incorrect key (`commitId`)
 - Changed `PipelineResult.model_validate_json` to `PipelineResult.model_validate` to fix validate bug
 - Fixed sourmash signature upload bug
 - Fixed erroneus empty array for resfinder
 - Fixed mlst not being produced in json output

### Changed

 - Changed parsing of metadata whereby `analysis_profile` doesn't need list comprehension
 - Updated pytests regarding addition of `assay` and `release_life_cycle`

## [1.1.0]

### Added

 - Added `spatyper` parsing, models and tests

### Fixed

 - Fixed `spatyper` parser if no prediction

### Changed

 - Changed processing of `sourmash` in config model

## [1.0.1]

### Added

### Fixed

 - Fixed `publish_docker_on_commit_to_master.yml` & `publish_docker_on_release.yml`
 - Fixed prp expecting `kraken` to always be in config (JASEN CI doesn't call `kraken`)

### Changed

## [1.0.0]

### Added

 - Added command to upload samples to Bonsai.
 - Added command for migrating old results to the new schema.

### Fixed

### Changed

 - Analysis profiles are now stored as a list to handle multiple profiles.
 - Replaced `create-bonsai-input` command with `parse`

## [0.11.5]

### Added

### Fixed

 - Fixed `bonsai-prp rerun-bonsai-input`
 - Fixed `.rstrip()` erroneous removal of "nln" suffix from end of sample id string (as it interprets it as a new line).
 - Fixed search for postalignqc files as suffix has changed from `_bwa.qc` to `_qc.json`.
 - Removed the inclusion Serotypefinder for saureus samples.
 - AmrFinder parser now correctly reports variants.

### Changed

## [0.11.4]

### Added

### Fixed

 - Fixed NG50 bug that couldn't process "-"

### Changed

## [0.11.3]

### Added

 - Added NG50 to bonsai input

### Fixed

### Changed

## [0.11.2]

### Added

### Fixed

 - Fixed issue where mlst results with no calls crashed PRP.

### Changed

 - Added mypy as test dependency

## [0.11.1]

### Added

### Fixed

 - Handle alt types for emmtyper

### Changed

## [0.11.0]

### Added

 - Added emmtyper and parser
 - Added pytests for emmtyper

### Fixed

### Changed

 - Changed Shigapass models to be consistent with other typing models
 - Changed Shigapass parsers to be consistent with other typing parsers
 - Changed ref genome related variables to be optional in quast

## [0.10.1]

### Added

### Fixed

 - Updated parsing of ChewBBACA allele calling annotations and novel alleles. This adds support for annotations introduced in v3.

### Changed

## [0.10.0]

### Added

 - Added flag to set verbosity level.
 - Validate TbProfiler schema version.
 - Added CLI command for adding IGV annotation tracks
 - Added `indel_variants` to json result and ability to filter vcf into various categories

### Fixed

 - Fixed genome_annotation appending bug
 - Fixed variant sorting as `reference_sequence` can be None

### Changed

 - Updated sample metadata in the output format. RunMetadata was split into two fields, one for sequencing and one for pipeline information. Lims id and sample name are now included in the SampleBase object.
 - Split SV and SNV from tbprofiler output
 - Update annotate_delly to extract SVs from vcf

## [0.9.3]

### Added

 - Add `sample_id` to prp output

### Fixed

### Changed

## [0.9.2]

### Added

### Fixed

 - Changed `--symlink_dir` to `--symlink-dir` for consistency

### Changed

 - Use `basename` when `symlink_dir` provided

## [0.9.1]

### Added

 - Added additional tests to ensure that Bonsai input data can be re-cast into a `PipelineResult` data format.

### Fixed

### Changed

 - Fixed some Pylint warnings.
 - Pylint ignores pysam functions since they are generated.

## [0.9.0]

### Added

 - Added Shigapass output
 - Added tests for the Shigapass parser.

### Fixed

 - Fixed minor issues with the ShigaPass parser.

### Changed

## [0.8.3]

### Added

### Fixed

 - Reordered lineage data models in the method index.

### Changed

## [0.8.2]

### Added

### Fixed

 - Updated lineage parser to work with TbProfiler v6.2

### Changed

 - Changes lineage datamodel to reflect changes in TbProfiler output

## [0.8.1]

### Added

 - Added species prediction and phylo group from Mykrobe.

### Fixed

### Changed

 - Changed `species_prediction` field to be a key-value indexed array to support multiple SPP predictions.

## [0.8.0]

### Added

 - Added `rerun_bonsai_input` to rerun bonsai-prp outputs when output format changes
 - Added `symlink_dir` as possible filepaths prefix for IGV inputs
 - Added kraken cutoff whereby species prediction needs to have >= 0.01% of read hits
 - Added phylogenetic statistics to result for tb
 - Added source of variant to output

### Fixed

 - Handling of tbprofiler v6.2.0 results

### Changed

 - Changed all click types to click.Path()
 - Removed `ref_accession != bam_ref_genome` check

## [0.7.1]

### Added

### Fixed

 - Fixed `ins_size`, `ins_size_dev` & `coverage_uniformity` parsing and models
 - Check first 1000 reads if paired instead of just first read

### Changed

## [0.7.0]

### Added

 - Added `sequencing_run` and `lims_id` to output (bonsai input)
 - Added function for annotating delly variants intersecting with resistance targets
 - Added capability of handling empty dictionaries from serotypefinder output
 - Added pytest for `prp annotate-delly`
 - Added `pyyaml` to docker image

### Fixed

 - Fixed `--output` arg re annotate delly

### Changed

 - Removed sample id from Sample object
 - Changed annotate delly output type

## [0.6.0]

### Added

 - Add optional SNV and structural variants to sample output
 - Add `n_read_pairs`

### Fixed

 - Calculation of `iqr_median` (now called `coverage_uniformity`)

### Changed

 - Renamed variables to be more informative (`median` to `median_cov`, `tot_reads` to `n_reads` & `mapped_reads` to `n_mapped_reads`)

## [0.5.0]

### Added

 - Add models for serotypefinder results
 - Add fx to parse serotypefinder results
 - Add --serotypefinder arg to cli
 - Add files for pytest re serotypefinder results for ecoli

### Fixed

 - Handle amrfinder --organism output

### Changed

 - Update pytest functions to incl. serotypefinder results for ecoli

## [0.4.0]

### Added

 - Add create-qc-result as sub arguement
 - Add QC class and parse_alignment_results to qc.py
 - Add picard, sambamba, java and r-base to Dockerfile
 - Add quartile1, median & quartile3 to postalignqc results and respective model
 - Add fx for formatting datetime for manually generated tbdbs

### Fixed

 - Dockerfile python version
 - Pydantic models
 - Python version error in Dockerfile
 - Test files regarding q1, median and q3

### Changed

 - Workflow that publishes to PyPI and Dockerhub separated into two workflows for testing
 - Publish to docker workflow started on completion of PyPI publishing
 - Changed VariantTypes and added VariantSuptype classification

## [0.3.1]

### Added

 - Workflow for docker image to be pushed to dockerhub
 - Image build file (Dockerfile)
 - Add get_db_version and reformat_date_str to utils.py
 - Workflow that builds and pushes to both dockerhub and PyPI

### Fixed

 - Git action versions

### Changed

 - Move utils.py from prp/parse/phenotype to prp/parse
 - Docker/PyPI publishing workflow added workflow_dispatch, removed permissions and changed secret variable names

## [0.3.0]

### Added

 - Pytest for Mycobacterium tuberculosis

### Fixed

 - Reordered variant models in ElementTypeResult
 - Fixed assignment of TbProfiler variant type

### Changed

 - Renamed mutations to variants
 - Removed prc_dup and dup from postAlnQc output
 - Added reference, note fields to PhenotypeInfo
 - Mykrobe output parser handles csv format instead of json
 - Split generic ResistanceVariant and ResistanceGene to one specified for individual tools
 - Include non resistance yeilding variants from tbprofiler

## [0.2.0]

### Added

 - CLI command for generating QC report for CDM
 - Parsing of Virulencefinder STX typing

### Fixed

 - Bug that prevented parsing of AMRfinder results

### Changed

 - Resfinder variant describe changed NT instead of codon.
 - Antibiotic class is stored with phenotypes.
 - Accession nr, gene symbol and AA change is stored for Resfinder variants

## [0.1.0]

### Added

 - Added PRP application from https://github.com/genomic-medicine-sweden/JASEN
 - CHANGELOG reminder github action for PRs
 - Test and test files for S.aureus and E.coli
 - Pytest github action

### Fixed

### Changed

# vininfo changelog

### v2.1.0 [2026-12-30]
* ++ Add X-Trail to Nissan model code T.
* ++ Allow 5 doors and 2WD for the Toyota code C.
* ** Fix missing region for WMIs starting with H and D.
* ** Fix Report Toyota instead of Scion for JTN.
* ** Restore Nissan details for 1N4, 1N6, 3N1, 3N8, JN1 and JN8.

### v2.0.0 [2026-11-15]
* !! Details. `body` attribute no longer carries doors, drive, cab and wheelbase - those are separate attributes now.
* ++ Details. Add extractors for Toyota, Ford North America and Mercedes-Benz.
* ++ WMI. Expand database from Wikibooks data, unify naming, drop entries duplicating 2-char prefixes.
* ** merge_wmi(). Fix quoting for names with apostrophes.

### v1.11.0 [2026-05-02]
* ++WMI. Add Tesla WMIs.
* ** WMI. 'JF1' changed to Subaru / Scion.

### v1.10.0 [2026-04-26]
* ++ Add details for Ford Australia.

### v1.9.2 [2025-09-20]
* ** Fixed a regression of Vin.years for unsupported year codes (closes #32).

### v1.9.1 [2025-06-13]
* ** Fix brand resolution bug introduced with Assembler support.

### v1.9.0 [2025-06-09]
* ++ Added Assembler info.
* ++ Countries database update.

### v1.8.0 [2024-01-30]

+ Add Serbia to countries.
+ Include Jeep Egypt codes.
* Add QA for Python 3.11.


### v1.7.0 [2021-12-25]

! Regions and Countries list is updated according to ISO 3780. Info for vehicles made before 2009 may be affected.
+ Model year check in Vin.verify_checksum() is now optional, on by default (see #19).


### v1.6.0 [2021-08-30]

+ WMI dict is updated.


### v1.5.1 [2021-07-14]

* Now using regex VIN validation.


### v1.5.0 [2021-02-04]

+ WMI database extended (see #8).


### v1.4.2 [2021-01-26]

* Added Kia WMI.


### v1.4.1 [2020-07-30]

* Fixed TypeError with some VINs (closes #6).


### v1.4.0 [2020-05-02]

! Dropped support for Py 2.
* Added QA for Py 3.8.
* Dropped QA for Py 3.5.


### v1.3.0

+ WMI database extended.


### v1.2.0

+ Added Vin.manufacturer_is_small property.
+ WMI database extended.


### v1.1.0

+ Allow extraction of basic information even for unsupported brands.


### v1.0.0

! Dropped QA for Python 2.
! Dropped QA for Python 3.4.
* AvtoVAZ transmission types made more specific.
* Celebrating 1.0.0.


### v0.3.0

+ Added basic info for Opel and Renault.
+ Details extractors definitions simplified.


### v0.2.0

+ Added basic info for Nissan.
* Coachwork renamed to body.


### v0.1.0

+ Basic functionality.

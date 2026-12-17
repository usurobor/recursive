// The one schema for a Cambium property. Draft, 17 December 2026.
// Changes to this file need the maintainer's explicit agreement. The commit carries the trailer
//   Schema-Agreed: <who, date, their words>
// and the workflow fails a commit that changes a .cue file under cambium/ without it.
// Validate:  cue vet -c -d '#Property' cambium/property.cue cambium/<path>/property.yaml
//
// Follows placebo's #Property (statement, why) and adds parameters and the cases.
// Read from the directory, never written in the file:
//   the property's name is its path;
//   its parts are the properties in the directories beneath it;
//   what settles it: check.py beside this file if there is one (a script performs the check),
//   else check.md if there is one (a reader performs the check as written there),
//   else the default reader given the statement and the cases.
//   A file is named for its role; its extension says who performs it.

#Property: {
	statement: string & !="" // one positive sentence; the only thing a reader is asked
	why:       string & !="" // what goes wrong without it

	// What the statement's {placeholders} stand for.
	parameters: [=~"^[a-z][a-z_]*$"]: string & !=""

	// A case is an input and an expected output.
	// Input: one value per parameter, and the evidence the judge is given.
	// Expected: the verdict and a one-sentence reason. These are never shown to the judge.
	cases: [...{
		for k, _ in parameters {(k): string & !=""}
		evidence: string & !=""
		verdict:  "pass" | "fail" | "unknown"
		reason:   string & !=""
	}]
}

// The one schema for a Cambium property. Draft, 17 December 2026.
// Changes to this file need the maintainer's explicit agreement. The commit carries the trailer
//   Schema-Agreed: <who, date, their words>
// and the workflow fails a commit that changes a .cue file under cambium/ without it.
// Validate:  cue vet -c -d '#Property' cambium/property.cue cambium/<path>/property.yaml
//
// Follows placebo's #Property (statement, why, by, script) and adds parameters and the cases.
// A property's name is its path. Whether it has parts is read from the directories beneath it.

#Property: {
	statement: string & !="" // one positive sentence; the only thing a reader is asked
	why:       string & !="" // what goes wrong without it
	by:        "reader" | "script"
	script?:   string & !="" // path of the script that settles it, when by is script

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

CellInfo is a project developed in Python both to develop additional computer science skills applied to biology and to obtain code that allows me to perform various functions such as:

- Get information about a protein via a uniprot API.
- Get the number of isoforms, if any.
- Get information about a protein based on the species you search for.

The code develops into two main trees:
- An entry with the primaryAccession ID(Q00987) allows you to request the file related to the specific protein or request its isoforms.
- An entry with the common name (Mdm2) instead allows access to a second tree that allows the search for the protein in specified species (specified by us).

The code may not be bug-related.

This code is not the complete program but just a skeleton since, in the future, my goal is to be able to insert BioPython algorithms to make it even more efficient.

In the future,I would like to be able to implement information obtained from GeneMania or other scientific sites with the aim of being able to simulate the cycles of the cell phase (G1,S,G2,M) interactively by being able to "turn certain genes on or off".

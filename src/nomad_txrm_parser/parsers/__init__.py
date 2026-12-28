from nomad.config.models.plugins import ParserEntryPoint


class NewParserEntryPoint(ParserEntryPoint):
    def load(self):
        from nomad_txrm_parser.parsers.parser import NewParser

        return NewParser(**self.model_dump())


parser_entry_point = NewParserEntryPoint(
<<<<<<< ours
    name='TXRMParser',
    description='Parser for .txrm files from IKTS.',
    mainfile_name_re='.*\.txrm',
=======
    name='NewParser',
    description='New parser entry point configuration.',
    mainfile_name_re=r'.*\.newmainfilename',
>>>>>>> theirs
)

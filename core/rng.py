from random import Random


class RngStreams:
    def __init__(self, seed: int, *stream_names: str):
        if len(set(stream_names)) != len(stream_names):
            raise ValueError('duplicate RNG stream name')

        RESERVED = {'seed', 'streams'}

        for name in stream_names:
            if name in RESERVED or name.startswith('_'):
                raise ValueError(f'reserved RNG stream name: {name!r}')

        self.seed = seed

        self.streams: dict[str, Random] = {}
        for s in stream_names:
            self.streams[s] = Random(f'{s}_{self.seed}')

    def __getattr__(self, name: str) -> Random:
        streams = self.__dict__.get('streams')
        
        if streams is None or name not in streams:
            raise AttributeError(f'Unknown RNG stream: {name}. Known streams: {', '.join(streams.keys())}') from None
        return streams[name]

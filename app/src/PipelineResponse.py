class PipelineResponse:
    @property
    def score(self):
        """Get the score of the pipeline response."""
        return self._score
    
    @score.setter
    def score(self, value):
        """Set the score of the pipeline response."""
        if not isinstance(value, (int, float)):
            raise ValueError("Score must be a number.")
        self._score = value

    @property
    def start(self):
        """Get the start index of the pipeline response."""
        return self._start
    
    @start.setter
    def start(self, value):
        """Set the start index of the pipeline response."""
        if not isinstance(value, int) or value < 0:
            raise ValueError("Start index must be a non-negative integer.")
        self._start = value

    @property
    def end(self):
        """Get the end index of the pipeline response."""
        return self._end
    
    @end.setter
    def end(self, value):
        """Set the end index of the pipeline response."""
        if not isinstance(value, int) or value < 0:
            raise ValueError("End index must be a non-negative integer.")
        self._end = value

    @property
    def answer(self):
        """Get the answer of the pipeline response."""
        return self._answer 
    
    @answer.setter
    def answer(self, value):
        """Set the answer of the pipeline response."""
        if not isinstance(value, str):
            raise ValueError("Answer must be a string.")
        self._answer = value
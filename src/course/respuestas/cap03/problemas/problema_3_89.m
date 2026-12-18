function problema_3_89()
  % Problema 3.89 (Alexander y Sadiku, 3.ª ed., sección 3.9): polarización de un transistor.
  % IB = (3 + 0.7 − VBE)/100k; VCE = 15 − 1k · β IB (figura 3.125).
  beta = 100;
  VBE = 0.7;   % V
  IB = (3 + 0.7 - VBE)/100e3;   % A; LTK base–emisor
  VCE = 15 - 1e3*beta*IB;   % V; LTK colector–emisor
  printf('IB = %.6g μA\n', IB*1e6);
  printf('VCE = %.6g V\n', VCE);
end

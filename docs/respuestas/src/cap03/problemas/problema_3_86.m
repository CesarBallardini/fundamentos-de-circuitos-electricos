function problema_3_86()
  % Problema 3.86 (Alexander y Sadiku, 3.ª ed., sección 3.9): un transistor con resistencia de emisor.
  % LTK de entrada: 30 mV = 1k I + 2k · 401 I; vo = −400 I · 5k (figura 3.122).
  i = 30e-3 / (1e3 + 2e3*401);   % A; LTK de entrada
  vo = -400*i*5e3;   % V
  printf('vo = %.6g mV\n', vo*1e3);
end

function problema_3_92()
  % Problema 3.92 (Alexander y Sadiku, 3.ª ed., sección 3.9): polarización por realimentación de colector.
  % LTK 12 V → 5 kΩ → 10 kΩ → base–emisor → 4 kΩ, con (1 + β) IB en el 5 kΩ y en el 4 kΩ (figura 3.128).
  beta = 100;
  VBE = 0.7;   % V
  IB = (12 - VBE)/(5e3*(1 + beta) + 10e3 + 4e3*(1 + beta));   % A
  printf('IB = %.6g μA\n', IB*1e6);
  printf('VC = %.6g V\n', 12 - 5e3*(1 + beta)*IB);
end

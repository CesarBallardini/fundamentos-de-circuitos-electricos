function problema_3_70()
  % Problema 3.70 (Alexander y Sadiku, 3.ª ed., sección 3.6): nodal por inspección con conductancias.
  % G diagonal: 3V1 = 4 + 4ix y 5V2 = −2 − 4ix, con ix = 2V1 (figura 3.114).
  V1 = 4 / (3 - 4*2);   % 3V1 = 4 + 4ix, con ix = 2V1
  V2 = (-2 - 4*2*V1) / 5;   % 5V2 = −2 − 4ix
  printf('ecuaciones = %s\n', '3V1 = 4 + 4ix, 5V2 = −2 − 4ix, con ix = 2V1');
  printf('V1 = %.6g V\n', V1);
  printf('V2 = %.6g V\n', V2);
end

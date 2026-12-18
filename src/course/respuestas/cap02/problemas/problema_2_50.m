function problema_2_50()
  % Problema 2.50 (Alexander y Sadiku, 3.ª ed., sección 2.7): un puente equilibrado de resistores iguales.
  % Puente equilibrado: Req = 2R || 2R = R; p = I^2 Req (figura 2.114).
  Req_sobre_R = 1 / (1/2 + 1/2);   % 2R || 2R, en unidades de R
  printf('R = %.6g Ω\n', 0.8 / (0.03^2 * Req_sobre_R));
end

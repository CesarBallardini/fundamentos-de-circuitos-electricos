function problema_10_91()
  % Problema 10.91 (Alexander y Sadiku, 3.ª ed., sección 10.9): oscilador con una red RLC serie.
  % f0 = 1/(2 pi sqrt(LC)); R para ganancia de lazo 1.
  L = 0.4e-3; C = 2e-9;
  f0_kHz = 1 / (2*pi*sqrt(L*C)) / 1e3;
  ganancia = 1 + 80/20;
  R_k = 10 * (ganancia - 1);                  % 5 10/(10 + R) = 1
  printf('a) f0 = %.6g kHz\n', f0_kHz);
  printf('b) R = %.6g kΩ\n', R_k);
end

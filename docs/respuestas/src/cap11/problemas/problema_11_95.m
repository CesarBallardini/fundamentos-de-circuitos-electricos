function problema_11_95()
  % Problema 11.95 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): máxima potencia en un altavoz.
  % Resonancia: ω = 1/√(LC); P = Vs²·4/14².
  L = 80e-3; C = 40e-9; Vs = 4.6;   % H, F, V rms
  omega = 1 / sqrt(L * C);
  printf('a) f = %.6g Hz\n', omega / (2 * pi));
  printf('b) P = %.6g W\n', Vs^2 * 4 / (10 + 4)^2);
end

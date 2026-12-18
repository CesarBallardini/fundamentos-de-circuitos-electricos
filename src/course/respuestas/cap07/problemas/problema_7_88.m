function problema_7_88()
  % Problema 7.88 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): diferenciador o integrador.
  tau = 300e3 * 200e-12;
  printf('τ = %.6g µs\n', tau * 1e6);
  printf('a) T mínimo = %.6g µs\n', tau / 0.1 * 1e6);
  printf('b) T máximo = %.6g µs\n', tau / 10 * 1e6);
end

function problema_12_77()
  % Problema 12.77 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): pérdidas en un generador.
  % P = 3600 0.85; pérdidas = P - 2500 - 3 80.
  p_gen = 3600 * 0.85;
  printf('P generador = %.6g W\n', p_gen);
  printf('pérdidas generador = %.6g W\n', p_gen - 2500 - 3 * 80);
end

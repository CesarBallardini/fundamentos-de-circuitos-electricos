function problema_13_77()
  % Problema 13.77 (Alexander y Sadiku, 3.ª ed., sección 13.7): transformador de poste para un foco.
  % El primario ve la tensión de fase: n = 120/(13.2 kV/sqrt(3)); I = (100/120) n.
  n = 120 / (13.2e3 / sqrt(3));
  n_rotulo = 120 / 13.2e3;
  printf('n = %.6g\n', n);
  printf('I línea = %.6g A\n', 100 / 120 * n);
  printf('con 13.2 kV en el primario: n = %.6g\n', n_rotulo);
  printf('con 13.2 kV en el primario: I línea = %.6g A\n', 100 / 120 * n_rotulo);
end

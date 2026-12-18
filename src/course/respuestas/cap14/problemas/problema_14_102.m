function problema_14_102()
  % Problema 14.102 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): pasabajas RC con fuente y carga.
  % fc = 1/(2πC·RTh): a) RTh = R; b) RTh = (Rs + R) ∥ RL.
  R = 4e3;
  C = 40e-9;
  Rs = 1e3;
  RL = 5e3;
  Rth = (Rs + R) * RL / (Rs + R + RL);
  printf('a) fc = %.6g Hz\n', 1 / (2 * pi * R * C));
  printf('b) fc = %.6g Hz\n', 1 / (2 * pi * Rth * C));
end

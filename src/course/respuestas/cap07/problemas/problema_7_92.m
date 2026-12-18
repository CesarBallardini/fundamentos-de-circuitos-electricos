function problema_7_92()
  % Problema 7.92 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): tensión en diente de sierra.
  C = 4e-9;
  printf('i subida = %.6g µA\n', C * 10 / 2e-3 * 1e6);
  printf('i bajada = %.6g mA\n', -C * 10 / 5e-6 * 1e3);
end

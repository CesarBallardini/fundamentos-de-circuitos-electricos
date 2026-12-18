function problema_2_81()
  % Problema 2.81 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): diseño de un divisor con carga.
  % Rp = R2 || 5k = 0.05 Req = 2 kΩ; R1 = Req - Rp (figura 2.140).
  Rp = 0.05 * 40e3;            % Vo/Vs = Rp/Req
  R1 = 40e3 - Rp;
  R2 = 1 / (1 / Rp - 1 / 5e3);
  printf('R1 = %.6g kΩ\n', R1 / 1e3);
  printf('R2 = %.6g kΩ\n', R2 / 1e3);
end

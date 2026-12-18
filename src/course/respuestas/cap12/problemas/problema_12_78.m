function problema_12_78()
  % Problema 12.78 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): capacitores para llevar el fp a 0.95.
  % Qc = (Q - P tan(acos 0.95))/3 por fase; C = Qc/(ω Vp^2).
  qc = (sqrt(60e3^2 - 51e3^2) - 51e3 * tan(acos(0.95))) / 3;
  printf('Qc por fase = %.6g var\n', qc);
  printf('C = %.6g F\n', qc / (2 * pi * 60 * (440 / sqrt(3))^2));
end

function problema_7_90()
  % Problema 7.90 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): punta atenuadora de un osciloscopio.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  Rp = 6e6;
  Rs = Rp / 9;   % Rs/(Rp + Rs) = 1/10
  printf('Rs = %.6g kΩ\n', Rs / 1e3);
  printf('Cs = %.6g pF\n', 15e-6 / par([Rp, Rs]) * 1e12);
end

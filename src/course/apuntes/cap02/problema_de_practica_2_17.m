function problema_de_practica_2_17()
  % Problema de práctica 2.17 (Alexander y Sadiku, 3.ª ed., sección 2.8, p. 64): un amperímetro de tres rangos.
  % Rn = Im Rm/(Ifs - Im), con Im = 1 mA y Rm = 50 Ω, para 1 A, 100 mA y 10 mA.
  % Respuesta del libro: 0.05 Ω, 0.505 Ω y 5.556 Ω.
  i_m = 1e-3; r_m = 50;   % A, Ω
  rn = @(i_fs) i_m * r_m / (i_fs - i_m);
  printf('a) Rn 1 A = %.6g Ω\n', rn(1));
  printf('b) Rn 100 mA = %.6g Ω\n', rn(0.1));
  printf('c) Rn 10 mA = %.6g Ω\n', rn(0.01));
end

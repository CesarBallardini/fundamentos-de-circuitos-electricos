function problema_de_practica_11_15()
  % Problema de práctica 11.15 (Alexander y Sadiku, 3.ª ed., sección 11.8, p. 483): corrección a fp unitario.
  % QC = Q1 = 140 kVAR; C = QC/(ω Vrms²); comprobación con P(tan θ1 − tan θ2) y con las corrientes.
  % Respuesta del libro: C = 30.69 mF.
  Q1 = 140e3; fp1 = 0.85; Vrms = 110; f = 60;   % VAR, atrasado, V, Hz
  w = 2 * pi * f;
  theta1 = acos(fp1);
  P = Q1 / tan(theta1);
  Qc = P * (tan(theta1) - tan(0));
  C = Qc / (w * Vrms^2);
  IL = P / fp1 / Vrms;
  printf('P = %.6g kW\n', P / 1e3);
  printf('Qc = %.6g kVAR\n', Qc / 1e3);
  printf('C = %.6g mF\n', C * 1e3);
  printf('Ic = %.6g A\n', w * C * Vrms);
  printf('IL en cuadratura = %.6g A\n', IL * sin(theta1));
end

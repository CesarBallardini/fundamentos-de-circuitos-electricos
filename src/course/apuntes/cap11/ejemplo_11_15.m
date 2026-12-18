function ejemplo_11_15()
  % Ejemplo 11.15 (Alexander y Sadiku, 3.ª ed., sección 11.8, p. 482): el capacitor que corrige el factor de potencia.
  % Q1 = P tan θ1, Q2 = P tan θ2, Qc = Q1 − Q2, C = Qc/(ωVrms²).
  % Respuesta del libro: Q1 = 3000 VAR, Q2 = 1314.4 VAR, Qc = 1685.6 VAR, C = 310.5 µF (con los ángulos redondeados
  % a 36.87° y 18.19°).
  P = 4e3; fp1 = 0.8; fp2 = 0.95;       % W, atrasados
  Vrms = 120; omega = 2 * pi * 60;     % V, rad/s
  Q1 = P * tan(acos(fp1));
  Q2 = P * tan(acos(fp2));
  Qc = Q1 - Q2;
  printf('Q1 = %.6g VAR\n', Q1);
  printf('Q2 = %.6g VAR\n', Q2);
  printf('Qc = %.6g VAR\n', Qc);
  printf('C = %.6g µF\n', Qc / (omega * Vrms^2) * 1e6);
end

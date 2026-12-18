function problema_11_40()
  % Problema 11.40 (Alexander y Sadiku, 3.ª ed., sección 11.5): capacitor para corregir el factor de potencia.
  % Qc = P(tan θ1 − tan θ2); C = Qc/(ωVrms²).
  P = 80e3; fp1 = 0.72; fp2 = 0.92;    % W, atrasados
  Vrms = 220; omega = 2 * pi * 60;     % V, rad/s
  Qc = P * (tan(acos(fp1)) - tan(acos(fp2)));
  printf('Qc = %.6g VAR\n', Qc);
  printf('C = %.6g F\n', Qc / (omega * Vrms^2));
end

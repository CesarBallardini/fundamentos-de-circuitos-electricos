function problema_11_73()
  % Problema 11.73 (Alexander y Sadiku, 3.ª ed., sección 11.8): tres cargas y la corrección del factor de potencia.
  % S = 10 + j7 kVA; Qc = P(tan θ1 − tan θ2); C = Qc/(ωVrms²); I = |S|/Vrms.
  Vrms = 240; omega = 2 * pi * 60;
  S = complex(10e3, 22e3 - 15e3);
  Qc = real(S) * (tan(acos(real(S) / abs(S))) - tan(acos(0.96)));
  printf('a) |S| = %.6g VA\n', abs(S));
  printf('b) I rms = %.6g A\n', abs(S) / Vrms);
  printf('c) Qc = %.6g VAR\n', Qc);
  printf('c) C = %.6g F\n', Qc / (omega * Vrms^2));
  printf('d) I rms = %.6g A\n', real(S) / 0.96 / Vrms);
end

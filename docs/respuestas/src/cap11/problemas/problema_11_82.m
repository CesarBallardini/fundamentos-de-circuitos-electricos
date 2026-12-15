function problema_11_82()
  % Problema 11.82 (Alexander y Sadiku, 3.ª ed., sección 11.9): calefactor, motor y corrección del factor de potencia.
  % S = 5 kW + 30 kVA∠acos(0.82); Qc = P(tan θ1 − tan θ2); C = Qc/(ωVrms²).
  Vrms = 240; omega = 2 * pi * 60;
  S = 5e3 + 30e3 * exp(1i * acos(0.82));
  Qc = real(S) * (tan(acos(real(S) / abs(S))) - tan(acos(0.9)));
  printf('a) |S| = %.6g VA\n', abs(S));
  printf('b) Q = %.6g VAR\n', imag(S));
  printf('c) Qc = %.6g VAR\n', Qc);
  printf('d) C = %.6g F\n', Qc / (omega * Vrms^2));
end

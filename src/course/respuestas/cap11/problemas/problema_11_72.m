function problema_11_72()
  % Problema 11.72 (Alexander y Sadiku, 3.ª ed., sección 11.8): dos cargas en paralelo y la corrección del conjunto.
  % S2 = S − S1; Qc = P(tan θ1 − tan θ2); C = Qc/(ωVrms²).
  S = complex(2400, 2400 * tan(acos(0.8)));
  S1 = complex(1500, 1500 * tan(acos(0.707)));
  S2 = S - S1;
  Qc = 2400 * (tan(acos(0.8)) - tan(acos(0.9)));
  if imag(S2) < 0
    tipo = 'adelantado';
  else
    tipo = 'atrasado';
  end
  printf('a) S2 = %.6g%+.6gj VA\n', real(S2), imag(S2));
  printf('a) fp2 = %.6g\n', real(S2) / abs(S2));
  printf('fp2 es = %s\n', tipo);
  printf('b) Qc = %.6g VAR\n', Qc);
  printf('b) C = %.6g F\n', Qc / (2 * pi * 60 * 120^2));
end

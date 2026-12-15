function problema_11_90()
  % Problema 11.90 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): capacitores para un generador.
  % Capacidad 2000/0.85 kVA; Q admisible = √(S² − P²) con P = 2300 kW; Qc = Q − Q admisible.
  nominal = 2000e3 / 0.85;   % VA
  S = complex(2000e3, 2000e3 * tan(acos(0.85))) + complex(300e3, 300e3 * tan(acos(0.8)));
  Q_admisible = sqrt(nominal^2 - real(S)^2);
  printf('S nominal = %.6g VA\n', nominal);
  printf('Q sin capacitores = %.6g VAR\n', imag(S));
  printf('Qc = %.6g VAR\n', imag(S) - Q_admisible);
end

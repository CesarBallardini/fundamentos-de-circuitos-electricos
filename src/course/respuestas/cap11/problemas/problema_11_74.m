function problema_11_74()
  % Problema 11.74 (Alexander y Sadiku, 3.ª ed., sección 11.8): fp de dos cargas y capacitor para fp unitario.
  % S = S1 + S2; fp = P/|S|; C = Q/(ωVrms²).
  S = complex(24e3, 24e3 * tan(acos(0.8))) + complex(40e3, 40e3 * tan(acos(0.95)));
  if imag(S) < 0
    tipo = 'adelantado';
  else
    tipo = 'atrasado';
  end
  printf('a) fp = %.6g\n', real(S) / abs(S));
  printf('fp es = %s\n', tipo);
  printf('b) C = %.6g F\n', imag(S) / (2 * pi * 60 * 120^2));
end

function problema_11_92()
  % Problema 11.92 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): planta con motor, capacitor y alumbrado.
  % S = Σ Sk; fp = P/|S|; I = |S|/V.
  S = complex(60e3, 60e3 * tan(acos(0.75))) + complex(0, -20e3) + complex(20e3, 0);
  if imag(S) < 0
    tipo = 'adelantado';
  else
    tipo = 'atrasado';
  end
  printf('a) Q = %.6g VAR\n', imag(S));
  printf('a) |S| = %.6g VA\n', abs(S));
  printf('b) fp = %.6g\n', real(S) / abs(S));
  printf('fp es = %s\n', tipo);
  printf('c) I = %.6g A\n', abs(S) / 550);
end

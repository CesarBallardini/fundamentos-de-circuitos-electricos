function problema_11_93()
  % Problema 11.93 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): potencia y fp de una fábrica.
  % S = Σ Sk; motor síncrono: P = |Q|/tan θ; fp = P/|S|.
  P_motor = 5 * 745.7;   % W
  S = complex(P_motor, P_motor * tan(acos(0.8))) + complex(1200, 0) + complex(10 * 120, 0) ...
      + complex(1600 / tan(acos(0.6)), -1600);
  if imag(S) < 0
    tipo = 'adelantado';
  else
    tipo = 'atrasado';
  end
  printf('a) P = %.6g W\n', real(S));
  printf('a) Q = %.6g VAR\n', imag(S));
  printf('b) fp = %.6g\n', real(S) / abs(S));
  printf('fp es = %s\n', tipo);
end

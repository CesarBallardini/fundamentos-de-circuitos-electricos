function problema_11_60()
  % Problema 11.60 (Alexander y Sadiku, 3.ª ed., sección 11.7): tensión de una fuente de corriente con dos cargas.
  % S = S1 + S2 = Vo I* con I = 6∠0°: Vo = S/6.
  S = complex(20e3, 20e3 * tan(acos(0.8))) + complex(16e3, 16e3 * tan(acos(0.9)));
  if imag(S) < 0
    tipo = 'adelantado';
  else
    tipo = 'atrasado';
  end
  printf('Vo rms = %.6g%+.6gj V\n', real(S / 6), imag(S / 6));
  printf('fp = %.6g\n', real(S) / abs(S));
  printf('fp es = %s\n', tipo);
end

function problema_19_16()
  % Problema 19.16 (Alexander y Sadiku, 3.ª ed., sección 19.2): tensión de salida de una red z cargada con una bobina.
  % Figura 19.77.
  z11 = 10; z12 = 6j; z21 = 6j; z22 = 4;
  Vs = 15; Zs = 5; ZL = 2j * 2;   % ZL = jwL con w = 2 rad/s
  ZTh = limpio(z22 - z12 * z21 / (z11 + Zs));
  VTh = limpio(z21 * Vs / (z11 + Zs));
  Vo = limpio(VTh * ZL / (ZTh + ZL));
  fase = angle(Vo) * 180 / pi;
  signo = '+';
  if fase < 0
    signo = '-';
  end
  vo = sprintf('$%.4g\\cos(2t %s %.4g^\\circ)$', abs(Vo), signo, abs(fase));
  printf('VTh = %.6g%+.6gj V\n', real(VTh), imag(VTh));
  printf('ZTh = %.6g Ω\n', real(ZTh));
  printf('Vo = %.6g%+.6gj V\n', real(Vo), imag(Vo));
  printf('vo(t) = %s V\n', vo);
end

function v = limpio(m)
  % Los valores de m por filas, sin el redondeo: un valor menor que 1e-10 veces el mayor es 0, y una parte real
  % o imaginaria menor que 1e-11 veces su valor también (y + 0 quita el signo de -0).
  v = reshape(m.', 1, []);
  v(abs(v) <= 1e-10 * max(abs(v))) = 0;
  re = real(v);
  im = imag(v);
  re(abs(re) <= 1e-11 * abs(v)) = 0;
  im(abs(im) <= 1e-11 * abs(v)) = 0;
  v = complex(re + 0, im + 0);
end

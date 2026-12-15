function problema_13_6()
  % Problema 13.6 (Alexander y Sadiku, 3.ª ed., sección 13.2): tensión y corriente de bobinas acopladas.
  % V1 = jwL1 I1 - jwM I2 y V2 = jwL2 I2 - jwM I1 (fasores de pico, w = 2000 rad/s).
  omega = 2000; L1 = 40e-3; L2 = 5e-3;
  M = 0.6 * sqrt(L1 * L2);
  V1 = 10; I2 = 2 * exp(-1j * pi / 2);
  I1 = (V1 + 1j * omega * M * I2) / (1j * omega * L1);
  V2 = 1j * omega * L2 * I2 - 1j * omega * M * I1;
  printf('I1 = %s A\n', cplx(I1));
  printf('i1(t) = %s A\n', senoide(I1, omega));
  printf('V2 = %s V\n', cplx(V2));
  printf('v2(t) = %s V\n', senoide(V2, omega));
end

function s = numero(x)
  % Número con 4 cifras significativas, como lo escribe la página de respuestas.
  if abs(x) < 1e-12
    s = '0';
    return
  end
  s = sprintf('%.4g', x);
  k = strfind(s, 'e');
  if ~isempty(k)
    s = sprintf('%s\\times 10^{%d}', s(1:k - 1), str2double(s(k + 1:end)));
  end
end

function s = senoide(x, omega)
  % Texto KaTeX de la función del tiempo del fasor x: A cos(wt + fase), con A y la fase (en grados) de x.
  fase = angle(x) * 180 / pi;
  if fase <= -180 + 1e-9
    fase = 180;
  end
  fase = round(fase * 1e10) / 1e10;
  argumento = [numero(omega) 't'];
  if abs(fase) > 1e-9
    signos = '+-';
    argumento = sprintf('%s %s %s^\\circ', argumento, signos((fase < 0) + 1), numero(abs(fase)));
  end
  s = sprintf('$%s\\cos(%s)$', numero(abs(x)), argumento);
end

function s = cplx(z)
  % Un complejo como a+bj (la forma que imprime Python), sin residuos de redondeo.
  partes = [real(z), imag(z)];
  partes(abs(partes) <= 1e-9 * abs(z)) = 0;
  s = sprintf('%.6g%+.6gj', partes(1), partes(2));
end

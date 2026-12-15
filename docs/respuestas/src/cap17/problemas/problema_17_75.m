function problema_17_75()
  % Problema 17.75 (Alexander y Sadiku, 3.ª ed., sección 17.8): capacitor de un pasabajas RC para un tren de pulsos.
  % cd = A tau/T; A1 = (2A/pi) sen(pi tau/T); w0 R C = sqrt((50 A1/cd)^2 - 1).
  A = 1; T = 10e-3; tau = 1e-3; R = 2e3;
  cd = A * tau / T;
  a1 = 2 * A / pi * sin(pi * tau / T);
  x = sqrt((50 * a1 / cd)^2 - 1);   % w0 R C
  C = x / (2 * pi / T * R);
  printf('cd = %s V\n', texto(cd));
  printf('A1 entrada = %s V\n', texto(a1));
  printf('C = %s µF\n', texto(C * 1e6));
end

function x = limpio(x)
  % Pone en cero los restos de redondeo (menos de 1e-12 de la escala) y quita el signo de los ceros.
  escala = max([1, abs(x(:)).']);
  re = real(x);
  im = imag(x);
  re(abs(re) < 1e-12 * escala) = 0;
  im(abs(im) < 1e-12 * escala) = 0;
  if all(im == 0)
    x = re + 0;
  else
    x = complex(re + 0, im + 0);
  end
end

function s = texto(x)
  % Números con 6 cifras separados por comas; un complejo se escribe a+bj.
  partes = cell(1, numel(x));
  for k = 1:numel(x)
    if imag(x(k)) == 0
      partes{k} = sprintf('%.6g', real(x(k)));
    else
      partes{k} = sprintf('%.6g%+.6gj', real(x(k)), imag(x(k)));
    end
  end
  s = strjoin(partes, ', ');
end

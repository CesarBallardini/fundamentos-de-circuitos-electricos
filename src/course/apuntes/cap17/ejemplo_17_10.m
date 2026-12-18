function ejemplo_17_10()
  % Ejemplo 17.10 (Alexander y Sadiku, 3.ª ed., sección 17.6, p. 784): serie exponencial de f = e^t en 0 < t < 2π.
  % cn = (e^(2 pi) - 1)/(2 pi (1 - j n)); c2 también con integral().
  % Respuesta del libro: cn = 85.07/(1 - j n).
  n = 0:4;
  c = (exp(2 * pi) - 1) ./ (2 * pi * (1 - 1j * n));
  opciones = {'AbsTol', 1e-14, 'RelTol', 1e-12};   % integral() con más precisión que la de omisión
  re = integral(@(t) exp(t) .* cos(2 * t), 0, 2 * pi, opciones{:}) / (2 * pi);
  im = -integral(@(t) exp(t) .* sin(2 * t), 0, 2 * pi, opciones{:}) / (2 * pi);
  c2 = complex(round(re * 1e9) / 1e9, round(im * 1e9) / 1e9);
  printf('∣cn∣ (n = 0…4) = %s\n', texto(limpio(abs(c))));
  printf('θn (n = 0…4) = %s °\n', texto(limpio(angle(c) * 180 / pi)));
  printf('c2 por integración = %s\n', texto(c2));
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

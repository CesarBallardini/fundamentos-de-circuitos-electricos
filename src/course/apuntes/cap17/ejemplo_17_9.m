function ejemplo_17_9()
  % Ejemplo 17.9 (Alexander y Sadiku, 3.ª ed., sección 17.5, p. 781): valor rms de la tensión del ejemplo 17.7.
  % Parseval con cuatro armónicas; exacto integrando v^2 = (pi e^t/senh pi)^2.
  % Respuesta del libro: Vrms = 1.649 V.
  n = 1:4;
  amplitudes = 2 ./ sqrt(1 + n.^2);
  opciones = {'AbsTol', 1e-14, 'RelTol', 1e-12};   % integral() con más precisión que la de omisión
  cuadrado = integral(@(t) (pi * exp(t) / sinh(pi)).^2, -pi, pi, opciones{:});
  printf('Vrms con n ≤ 4 = %s V\n', texto(sqrt(1 + sum(amplitudes.^2) / 2)));
  printf('Vrms exacto = %s V\n', texto(sqrt(cuadrado / (2 * pi))));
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

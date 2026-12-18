function problema_17_17()
  % Problema 17.17 (Alexander y Sadiku, 3.ª ed., sección 17.3): paridad de cinco funciones.
  % Se compara f(-t) con f(t) y con -f(t) en varios instantes.

  printf('a) 1 + t = %s\n', paridad(@(t) 1 + t));
  printf('b) t² − 1 = %s\n', paridad(@(t) t.^2 - 1));
  printf('c) cos nπt sen nπt = %s\n', paridad(@(t) cos(3 * pi * t) .* sin(3 * pi * t)));
  printf('d) sen² πt = %s\n', paridad(@(t) sin(pi * t).^2));
  printf('e) e^(−t) = %s\n', paridad(@(t) exp(-t)));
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

function s = paridad(f)
  % 'par', 'impar' o 'ninguna', comparando f(-t) con +-f(t) en 50 instantes.
  t = linspace(0.1, 2, 50);
  if all(abs(f(-t) - f(t)) < 1e-8)
    s = 'par';
  elseif all(abs(f(-t) + f(t)) < 1e-8)
    s = 'impar';
  else
    s = 'ninguna';
  end
end

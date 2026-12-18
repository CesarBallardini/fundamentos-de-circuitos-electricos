function ejemplo_17_5()
  % Ejemplo 17.5 (Alexander y Sadiku, 3.ª ed., sección 17.3, p. 773): triangular impar y de media onda, T = 4 s.
  % Impar y de media onda: bn = (8/T) integral de t sen(n w0 t) de 0 a 1 = 8 sen(n pi/2)/(n pi)^2.
  % Respuesta del libro: bn = 8 (-1)^((n-1)/2)/(n pi)^2 para n impar.
  n = 1:5;
  bn = 8 * sin(n * pi / 2) ./ (n * pi).^2;
  printf('a0 = %s\n', texto(0));
  printf('b1…b5 = %s\n', texto(limpio(bn)));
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

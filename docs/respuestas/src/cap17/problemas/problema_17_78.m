function problema_17_78()
  % Problema 17.78 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): la cd que suma 5 % de potencia.
  % P = sum(Vn^2)/R; Vcd^2/R = 0.05 P.
  R = 5;
  p = (40^2 + 20^2 + 10^2) / R;
  printf('a) P = %s W\n', texto(p));
  printf('b) Vcd = %s V\n', texto(sqrt(0.05 * p * R)));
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

function problema_17_61()
  % Problema 17.61 (Alexander y Sadiku, 3.ª ed., sección 17.6): serie a partir de espectros de amplitud y fase dados.
  % an = An cos(phi_n), bn = -An sen(phi_n); Frms = sqrt(A0^2 + sum(An^2)/2).
  A = [4 2 1 0.5];              % amplitudes de n = 1...4
  phi = [-50 -35 -25 -20] * pi / 180;
  printf('a) f(t) = %s\n', '6 + 4 cos(t − 50°) + 2 cos(2t − 35°) + cos(3t − 25°) + 0.5 cos(4t − 20°)');
  printf('a1…a4 = %s\n', texto(limpio(A .* cos(phi))));
  printf('b1…b4 = %s\n', texto(limpio(-A .* sin(phi))));
  printf('b) Frms = %s\n', texto(sqrt(6^2 + sum(A.^2) / 2)));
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

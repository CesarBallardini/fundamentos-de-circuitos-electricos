function problema_19_96()
  % Problema 19.96 (Alexander y Sadiku, 3.ª ed., sección 19.9): un pasabajas de Butterworth de cuarto orden.
  k = fraccion_continua([1 0 3.414 0 1], [2.613 0 2.613 0]);   % y22 = parte par/parte impar
  printf('L1 (serie, junto a la fuente) = %.6g H\n', real(k(4)));
  printf('C2 (derivación) = %.6g F\n', real(k(3)));
  printf('L3 (serie) = %.6g H\n', real(k(2)));
  printf('C4 (derivación, junto a la carga) = %.6g F\n', real(k(1)));
end

function k = fraccion_continua(a, b)
  % Los k de la fracción continua de a/b alrededor de s -> inf (primera forma de Cauer): cada cociente es k s.
  k = [];
  while any(b)
    [q, r] = deconv(a, b);
    k(end + 1) = q(1);
    r(abs(r) <= 1e-9 * max(abs(a))) = 0;
    if ~any(r)
      break;
    end
    r = r(find(r, 1):end);   % sin los ceros de adelante
    a = b;
    b = r;
  end
end

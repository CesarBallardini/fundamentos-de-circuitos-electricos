function varargout = ejemplo_1_7()
  % Ejemplo 1.7 (Alexander y Sadiku, 3.a ed., seccion 1.6): potencia de cada elemento (figura 1.15).
  % Los elementos 2 y 3 se modelan con resistores R = v/i: R2 = 12/5 ohm y R3 = 8/6 ohm.
  % Planteo MNA: incognitas [va; vb; I; iV], con I la corriente de control (de a a b por R2)
  % e iV la corriente por la fuente de 20 V de + a -, por dentro.
  % Respuesta del libro: p1 = -100 W, p2 = 60 W, p3 = 48 W, p4 = -8 W.
  R2 = 12/5; R3 = 8/6;
  A = [0,  0,     1,        1;    % nodo a: I + iV = 0
       0,  1/R3, -1 - 0.2,  0;    % nodo b: vb/R3 - I - 0.2 I = 0
       1, -1,    -R2,       0;    % elemento 2: va - vb = R2 I
       1,  0,     0,        0];   % fuente: va = 20
  b = [0; 0; 0; 20];
  x = A \ b;
  va = x(1); vb = x(2); I = x(3); iV = x(4);
  % Potencia absorbida por cada elemento (convencion pasiva).
  P = [va*iV, (va - vb)*I, vb^2/R3, vb*(-0.2*I)];
  r = struct('A', A, 'b', b, 'va', va, 'vb', vb, 'I', I, 'iV', iV, 'P', P, 'sumaP', sum(P));
  if nargout > 0
    varargout{1} = r;
  else
    printf('va = %.4f V\nvb = %.4f V\nI = %.4f A\n', va, vb, I);
    printf('p1 = %.4f W\np2 = %.4f W\np3 = %.4f W\np4 = %.4f W\n', P);
    printf('Suma de potencias absorbidas: %.2e W\n', r.sumaP);
  end
end

%!test
%! r = ejemplo_1_7();
%! assert(r.I, 5, 1e-12);
%! assert(r.vb, 8, 1e-12);
%! assert(r.P, [-100, 60, 48, -8], 1e-9);
%! assert(r.sumaP, 0, 1e-9);
